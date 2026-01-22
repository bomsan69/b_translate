export async function getSettings() {
  const result = await chrome.storage.sync.get(['apiUrl', 'apiKey']);
  return {
    apiUrl: result.apiUrl || '',
    apiKey: result.apiKey || ''
  };
}

export async function setSettings({ apiUrl, apiKey }) {
  await chrome.storage.sync.set({ apiUrl, apiKey });
}

export function isValidUrl(url) {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
}
