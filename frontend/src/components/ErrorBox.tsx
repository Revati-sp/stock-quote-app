interface Props {
  message: string;
}

export default function ErrorBox({ message }: Props) {
  return (
    <div className="error-box" role="alert">
      <span className="error-icon">⚠️</span>
      <span>{message}</span>
    </div>
  );
}
