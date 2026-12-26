import { useState } from 'react'
import { createScan } from './api/client.js'
import IssueCard from './components/IssueCard.jsx'
import ScanForm from './components/ScanForm.jsx'

export default function App() {
  const [scan, setScan] = useState(null)
  const [error, setError] = useState('')
  const [isBusy, setIsBusy] = useState(false)

  async function handleScan(url) {
    setIsBusy(true)
    setError('')
    try {
      setScan(await createScan(url))
    } catch (problem) {
      setError(problem.message)
    }
    setIsBusy(false)
  }

  return (
    <main>
      <h1>Accessibility Checker</h1>
      <ScanForm onScan={handleScan} isBusy={isBusy} />
      {error && <p role="alert" className="error">{error}</p>}
      {scan && (
        <section>
                    <h2>{scan.page_title}</h2>
          <p>Problems found: {scan.issues.length}</p>
          <ul className="issues">
            {scan.issues.map((issue) => (
              <IssueCard key={issue.rule_id} issue={issue} />
            ))}
          </ul>
        </section>
      )}
    </main>
  )
}