import { useState } from "react";
import UploadForm from "./UploadForm";
import ResultDisplay from "./ResultDisplay";

function App() {
  const [result, setResult] = useState(null);

  return (
<div
  style={{
    padding: "30px",
    fontFamily: "Arial",
    backgroundColor: "#000",
    minHeight: "100vh",
    color: "blue"
  }}
>


      <h1 style={{ fontWeight: "bold" }}>
  <span style={{ color: "#f36259" }}>INSURANCE CLAIMS </span>
  <span style={{ color: "#EED8C7" }}>AI </span>
  <span style={{ color: "red" }}>Agent</span>
</h1>

      <UploadForm setResult={setResult} />
      {result && <ResultDisplay result={result} />}
    </div>
  );
}

export default App;
