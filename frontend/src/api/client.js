async function request(path, options) {
  const response = await fetch(`/api${path}`, options)
  if (!response.ok) throw new Error('That did not work. Check the address and the backend.')
  return response.json()
}

function post(path, body) {
  return request(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
}

export const createScan = (url) => post('/scans', { url })
export const explainIssue = (issueId) => post(`/issues/${issueId}/explanation`, {})