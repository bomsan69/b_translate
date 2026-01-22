import { translate } from '../shared/api.js';
import { getSettings } from '../shared/storage.js';
import { detectSourceLang, getDefaultTarget } from '../shared/lang.js';

const sourceLangSelect = document.getElementById('sourceLang');
const targetLangSelect = document.getElementById('targetLang');
const swapBtn = document.getElementById('swapBtn');
const inputText = document.getElementById('inputText');
const outputText = document.getElementById('outputText');
const translateBtn = document.getElementById('translateBtn');
const clearBtn = document.getElementById('clearBtn');
const copyBtn = document.getElementById('copyBtn');
const messageEl = document.getElementById('message');
const settingsWarning = document.getElementById('settingsWarning');
const openSettingsBtn = document.getElementById('openSettingsBtn');
const settingsIconBtn = document.getElementById('settingsIconBtn');
const charCounter = document.getElementById('charCounter');

const MAX_INPUT = 5000;

let currentSettings = null;

async function loadSettings() {
  currentSettings = await getSettings();
  const hasSettings = currentSettings.apiUrl && currentSettings.apiKey;
  
  if (hasSettings) {
    settingsWarning.classList.add('hidden');
  } else {
    settingsWarning.classList.remove('hidden');
  }
  
  return hasSettings;
}

function showMessage(text, type = 'error') {
  messageEl.textContent = text;
  messageEl.className = `message ${type}`;
  setTimeout(() => {
    messageEl.className = 'message';
  }, 3000);
}

function updateTranslateButton() {
  const hasInput = inputText.value.trim() !== '';
  translateBtn.disabled = !hasInput || translateBtn.classList.contains('loading');
}

function updateCharacterCount() {
  const length = inputText.value.length;
  const words = inputText.value.trim() ? inputText.value.trim().split(/\s+/).length : 0;
  
  charCounter.textContent = `${length} / ${MAX_INPUT} (${words} words)`;
  
  charCounter.classList.remove('warning', 'limit');
  if (length >= MAX_INPUT) {
    charCounter.classList.add('limit');
  } else if (length >= MAX_INPUT * 0.9) {
    charCounter.classList.add('warning');
  }
}

async function performTranslation() {
  const input = inputText.value.trim();
  if (!input) return;

  const hasSettings = await loadSettings();
  if (!hasSettings) {
    showMessage('Please set API URL/Key in Settings');
    return;
  }

  let source = sourceLangSelect.value;
  const target = targetLangSelect.value;

  if (source === 'auto') {
    source = detectSourceLang(input);
  }

  translateBtn.disabled = true;
  translateBtn.classList.add('loading');
  translateBtn.textContent = 'Translating...';
  outputText.value = '';

  try {
    const result = await translate({
      apiUrl: currentSettings.apiUrl,
      apiKey: currentSettings.apiKey,
      source,
      target,
      text: input
    });
    
    outputText.value = result;
  } catch (error) {
    showMessage(error.message || 'Translation failed');
    outputText.value = '';
  } finally {
    translateBtn.disabled = false;
    translateBtn.classList.remove('loading');
    translateBtn.textContent = 'Translate';
    updateTranslateButton();
  }
}

function swapLanguages() {
  const sourceValue = sourceLangSelect.value;
  const targetValue = targetLangSelect.value;

  if (sourceValue === 'auto') {
    sourceLangSelect.value = targetValue;
    targetLangSelect.value = 'auto';
  } else {
    sourceLangSelect.value = targetValue;
    targetLangSelect.value = sourceValue;
  }

  const inputValue = inputText.value;
  const outputValue = outputText.value;

  if (outputValue) {
    inputText.value = outputValue.substring(0, MAX_INPUT);
    outputText.value = '';
    updateCharacterCount();
  }

  updateTranslateButton();
}

async function copyToClipboard() {
  const text = outputText.value;
  if (!text) return;

  try {
    await navigator.clipboard.writeText(text);
    copyBtn.textContent = 'Copied!';
    setTimeout(() => {
      copyBtn.textContent = 'Copy';
    }, 1500);
  } catch (error) {
    showMessage('Failed to copy to clipboard');
  }
}

function clearAll() {
  inputText.value = '';
  outputText.value = '';
  updateTranslateButton();
  updateCharacterCount();
}

sourceLangSelect.addEventListener('change', () => {
  if (sourceLangSelect.value !== 'auto' && sourceLangSelect.value === targetLangSelect.value) {
    targetLangSelect.value = getDefaultTarget(sourceLangSelect.value);
  }
  updateTranslateButton();
});

targetLangSelect.addEventListener('change', updateTranslateButton);
inputText.addEventListener('input', () => {
  updateTranslateButton();
  updateCharacterCount();
});
swapBtn.addEventListener('click', swapLanguages);
translateBtn.addEventListener('click', performTranslation);
clearBtn.addEventListener('click', clearAll);
copyBtn.addEventListener('click', copyToClipboard);
openSettingsBtn.addEventListener('click', () => {
  chrome.runtime.openOptionsPage();
});
settingsIconBtn.addEventListener('click', () => {
  chrome.runtime.openOptionsPage();
});

loadSettings();
updateTranslateButton();
updateCharacterCount();
