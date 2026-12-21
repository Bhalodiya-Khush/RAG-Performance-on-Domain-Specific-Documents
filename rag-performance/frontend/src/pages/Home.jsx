export default function Home({ healthStatus }) {
  return (
    <main className="page">
      <h1>RAG Performance on Domain-Specific Documents</h1>
      <p className={healthStatus === 'connected' ? 'status connected' : 'status'}>
        Backend: {healthStatus}
      </p>
      <div className="navigation-placeholder">
        <button type="button" disabled>Chat</button>
        <button type="button" disabled>Performance Comparison</button>
      </div>
    </main>
  )
}
