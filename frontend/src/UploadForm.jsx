import axios from "axios";
import { useState } from "react";
import "./UploadForm.css";

function UploadForm({ setResult }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false); // NEW

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!file) {
      alert("Please select a file");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);
      setSuccess(false); // reset success

      const response = await axios.post(
        "http://127.0.0.1:8000/process-claim/",
        formData,
        {
          headers: { "Content-Type": "multipart/form-data" },
        }
      );

      setResult(response.data);

      // success animation trigger
      setSuccess(true);
      setTimeout(() => setSuccess(false), 3000);

    } catch (error) {
      alert("Error uploading file");
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="upload-form">
      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button type="submit" disabled={loading}>
        {loading ? "Processing..." : "Upload Claim"}
      </button>

      {/* SUCCESS MESSAGE */}
      {success && (
        <div className="success-msg">
          ✅ Upload Successful!
        </div>
      )}
    </form>
  );
}

export default UploadForm;
