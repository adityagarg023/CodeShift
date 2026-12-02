import { useState } from "react";
import { predictOutput } from "../api.js";

const Output = ({ code, language }) => {
  const [loading, setLoading] = useState(false);
  const [output, setOutput] = useState("");
  const [error, setError] = useState("");

  const handleRun = async () => {
    try {
      setLoading(true);
      setError("");
      setOutput("");

      const result = await predictOutput(code, language);
      setOutput(result);
    } catch (error) {
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="ml-10 mt-10">
      <button
        onClick={handleRun}
        disabled={loading}
        className="text-white flex px-4 py-1 bg-[#191919] border border-solid border-white text-[1.8vh] font-bold"
      >
        {loading ? "Running..." : "Run"}
      </button>

      <pre className="bg-[#1E1E1E] mr-2 w-[20vw] h-[74vh] overflow-auto whitespace-pre-wrap p-3 text-white mt-3">
        <p>codeshift: </p> {output}
      </pre>

      {error && <p className="text-red-500">{error}</p>}
    </div>
  );
};

export default Output;
