import "./ResultDisplay.css";

function ResultDisplay({ result }) {
  return (
    <div className="result-container" style={{ marginTop: "20px" }}>

      <h2>Result</h2>

      <h3>Extracted Fields:</h3>
      <pre>{JSON.stringify(result.extractedFields, null, 2)}</pre>

      <h3>Missing Fields:</h3>
      <pre>{JSON.stringify(result.missingFields, null, 2)}</pre>

      <h3>Recommended Route:</h3>
      <p>{result.recommendedRoute}</p>

      <h3>Reason:</h3>
      <p>{result.reasoning}</p>
    </div>
  );
}

export default ResultDisplay;
