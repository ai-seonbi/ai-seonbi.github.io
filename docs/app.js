// No analytics, cookies, browser storage or outgoing API requests.
const copyButton = document.querySelector('[data-copy-caption]');
if (copyButton) copyButton.addEventListener('click', async () => {
  const caption = document.querySelector('[data-caption]').textContent.trim();
  const status = document.querySelector('[data-copy-status]');
  try {
    await navigator.clipboard.writeText(caption);
    status.textContent = '소개 문구를 복사했습니다.';
  } catch {
    status.textContent = '복사할 수 없습니다. 위 문구를 직접 선택해 복사해 주세요.';
  }
});

if (document.querySelector('[data-receive]')) {
  const params = new URLSearchParams(location.search);
  const resource = params.get('resource');
  // Campaign metadata identifies content only. It never proves identity or follow status.
  // Deliberately do not persist, forward or display arbitrary query values.
  const catalog = JSON.parse(document.querySelector('[data-resource-catalog]').textContent);
  const item = params.getAll('resource').length === 1 && catalog.find(x => x.id === resource);
  const versionValid = !params.has('version') || (params.getAll('version').length === 1 && params.get('version') === item?.version);
  if (item && versionValid) {
    document.querySelector('[data-receive-empty]').hidden = true;
    document.querySelector('[data-receive-brand]').hidden = false;
    document.querySelector('[data-receive-title]').textContent = item.title;
    document.querySelector('[data-receive-description]').textContent = item.description + ' 팔로우 확인 없이 누구나 받을 수 있는 공개 자료입니다.';
    document.querySelector('[data-receive-link]').href = '../resources/' + encodeURIComponent(item.id) + '/';
  }
}
