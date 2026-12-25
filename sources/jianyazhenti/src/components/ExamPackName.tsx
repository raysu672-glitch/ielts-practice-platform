import { examPackCode, type PartRef } from '../lib/assignments'

export default function ExamPackName({
  subject,
  parts,
  title,
}: {
  subject: string
  parts?: Array<Pick<PartRef, 'bookId' | 'testNo' | 'sPart'>>
  title: string
}) {
  const code = examPackCode(subject, parts)
  return (
    <>
      {title}
      {code ? <span className="exam-ctp">{code}</span> : null}
    </>
  )
}
