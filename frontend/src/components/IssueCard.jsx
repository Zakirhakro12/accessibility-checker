export default function IssueCard({ issue }) {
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
    </li>
  )
}