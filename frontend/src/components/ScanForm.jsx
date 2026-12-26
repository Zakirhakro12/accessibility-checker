import { useState } from 'react'

export default function ScanForm({ onScan, isBusy }) {
  const [url, setUrl] = useState('')

  function handleSubmit(event) {
    event.preventDefault()
    onScan(url)
  }

  return (
    <form className="scan-form" onSubmit={handleSubmit}>
      <label htmlFor="url">Page address</label>
      <div className="field-row">
        <input id="url" required value={url} onChange={(event) => setUrl(event.target.value)} />
        <button className="button-main" disabled={isBusy}>
          {isBusy ? 'Scanning…' : 'Scan page'}
        </button>
      </div>
    </form>
  )
}
