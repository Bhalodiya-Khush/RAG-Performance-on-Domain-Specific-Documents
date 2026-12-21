import ChatBox from '../components/ChatBox'
import DocumentUpload from '../components/DocumentUpload'
import DomainSelector from '../components/DomainSelector'
import ApproachSelector from '../components/ApproachSelector'

export default function Chat() {
  return (
    <main className="page">
      <h1>Chat</h1>
      <DocumentUpload />
      <DomainSelector />
      <ApproachSelector />
      <ChatBox />
    </main>
  )
}
