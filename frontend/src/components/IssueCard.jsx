import { useState } from 'react'
import { explainIssue } from '../api/client.js'

export default function IssueCard({ issue }) {
  const [help, setHelp] = useState(null)
  const [error, setError] = useState('')
  const [isBusy, setIsBusy] = useState(false)

  async function handleExplain() {
    setIsBusy(true)
    setError('')
    try {
      setHelp(await explainIssue(issue.id))
    } catch (problem) {
      setError(problem.message)
    }
    setIsBusy(false)
  }

  return (
    <li className={`issue impact-${issue.impact}`}>
      <p className="issue-meta">
        <span className="impact">{issue.impact}</span>
        <span>WCAG {issue.criteria.join(', ') || 'best practice'}</span>
      </p>
      <h3>{issue.title}</h3>
      <div className="code">
        <pre tabIndex={0}>{issue.html}</pre>
      </div>

      {!help && (
        <button className="button-second" onClick={handleExplain} disabled={isBusy}>
          {isBusy ? 'Looking up the rule…' : 'Explain and fix'}
        </button>
      )}
      {error && <p role="alert" className="error">{error}</p>}
      {help && (
        <div className="explanation">
          <p className="message-answer">{help.explanation}</p>
          <div className="code">
            <pre tabIndex={0}>{help.fixed_code}</pre>
          </div>
          <a href={help.source_url}>{help.source_title}</a>
          <p className="note">{help.written_by_ai ? 'Written by AI.' : 'From our WCAG notes.'}</p>
        </div>
      )}
    </li>
  )
}
