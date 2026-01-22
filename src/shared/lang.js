export function detectSourceLang(text) {
  if (!text || text.trim() === '') return 'en';
  return /[가-힣]/.test(text) ? 'ko' : 'en';
}

export function getDefaultTarget(source) {
  return source === 'ko' ? 'en' : 'ko';
}
