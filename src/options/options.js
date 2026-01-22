import { getSettings, setSettings, isValidUrl } from '../shared/storage.js';

const settingsForm = document.getElementById('settingsForm');
const apiUrlInput = document.getElementById('apiUrl');
const apiKeyInput = document.getElementById('apiKey');
const saveBtn = document.getElementById('saveBtn');
const messageEl = document.getElementById('message');
const backToTranslatorBtn = document.getElementById('backToTranslatorBtn');

async function loadSettings() {
  const settings = await getSettings();
  apiUrlInput.value = settings.apiUrl || '';
  apiKeyInput.value = settings.apiKey || '';
}

function showMessage(text, type = 'error') {
  messageEl.textContent = text;
  messageEl.className = `message ${type}`;
  setTimeout(() => {
    messageEl.className = 'message';
  }, 3000);
}

function validateForm() {
  const apiUrl = apiUrlInput.value.trim();
  const apiKey = apiKeyInput.value.trim();

  if (!apiUrl) {
    showMessage('Please enter valid API URL');
    return false;
  }

  if (!isValidUrl(apiUrl)) {
    showMessage('Please enter a valid URL (e.g., https://api.example.com)');
    return false;
  }

  if (!apiKey) {
    showMessage('Please enter valid API Key');
    return false;
  }

  return true;
}

async function saveSettings(e) {
  e.preventDefault();

  if (!validateForm()) {
    return;
  }

  const apiUrl = apiUrlInput.value.trim();
  const apiKey = apiKeyInput.value.trim();

  try {
    await setSettings({ apiUrl, apiKey });
    showMessage('Saved successfully', 'success');
  } catch (error) {
    showMessage('Failed to save settings');
  }
}

settingsForm.addEventListener('submit', saveSettings);

backToTranslatorBtn.addEventListener('click', () => {
  window.close();
});

loadSettings();
