# AI Translator Chrome Extension

A simple Chrome extension for Korean ↔ English translation using a custom API.

## Features

- Bidirectional translation (Korean ↔ English)
- Auto language detection
- Swap source/target languages
- Copy translated text to clipboard
- Configurable API URL and API Key
- Settings persistence using Chrome storage

## Installation

### Developer Mode

1. Open Chrome and navigate to `chrome://extensions`
2. Enable **Developer mode** in the top right corner
3. Click **Load unpacked**
4. Select the project directory (`b_translate`)

## Setup

1. Click the extension icon in the Chrome toolbar
2. Click **Open Settings** in the popup
3. Enter your **API URL** (e.g., `https://api.example.com`)
4. Enter your **API Key**
5. Click **Save**

## Usage

1. Click the extension icon to open the translator popup
2. Select source and target languages (or use Auto)
3. Enter the text you want to translate
4. Click **Translate**
5. Copy the result using the **Copy** button

## API Format

The extension expects the API to follow this format:

### Request
```
POST {API_URL}/translate
Headers:
  Content-Type: application/json
  X-API-Key: {API_KEY}

Body:
{
  "source_language": "ko",
  "target_language": "en",
  "text": "안녕하세요"
}
```

### Response
```json
{
  "original_text": "Hello",
  "translated_text": "안녕",
  "source_language": "en",
  "target_language": "ko",
  "evaluation_score": 0.95,
  "attempts": 1
}
```

## Security Notice

⚠️ Your API Key is stored locally in Chrome's storage sync. For better security:
- Use API keys with limited permissions and expiration
- Do not share your extension or API key with others
- Implement rate limiting and origin restrictions on your API server

## Permissions

- `storage`: Required to save API URL and API Key settings
- `<all_urls>`: Required to make requests to user-configured API endpoints

## Development

The extension uses:
- **Manifest V3**
- Pure HTML/CSS/JavaScript (no frameworks)
- Chrome Storage API
- Fetch API for network requests

## File Structure

```
b_translate/
├── manifest.json
├── README.md
└── src/
    ├── popup/
    │   ├── popup.html
    │   ├── popup.css
    │   └── popup.js
    ├── options/
    │   ├── options.html
    │   ├── options.css
    │   └── options.js
    └── shared/
        ├── storage.js
        ├── api.js
        └── lang.js
```

## Troubleshooting

**Translation doesn't work**
- Ensure API URL and API Key are configured in Settings
- Check that the API URL is correct and accessible
- Verify the API response format matches the expected structure

**Can't copy text**
- Make sure you have granted clipboard permissions to Chrome

**Settings not saving**
- Check Chrome sync is enabled if using sync storage
- Try refreshing the extension page
