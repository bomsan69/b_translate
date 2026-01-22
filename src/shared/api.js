export async function translate({ apiUrl, apiKey, source, target, text }) {
  if (!apiUrl || !apiKey) {
    throw new Error('Configuration required');
  }

  let url = apiUrl;
  if (!url.includes('/translate')) {
    url = url.endsWith('/') ? `${url}translate` : `${url}/translate`;
  }

  try {
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-API-Key': apiKey
      },
      body: JSON.stringify({
        source_language: source,
        target_language: target,
        text: text
      })
    });

    if (!response.ok) {
      throw new Error('Translation failed');
    }

    const data = await response.json();
    
    if (!data.translated_text) {
      throw new Error('Invalid response');
    }

    return data.translated_text;
  } catch (error) {
    if (error.name === 'TypeError' || error.message.includes('fetch')) {
      throw new Error('Request failed');
    }
    throw error;
  }
}
