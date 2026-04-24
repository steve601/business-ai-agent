import { useState } from "react";
import InputForm from "../components/InputForm";
import ResultDisplay from "../components/ResultDisplay";
import { generateBusiness } from "../services/api";

const Home = () => {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleGenerate = async (message) => {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await generateBusiness(message);
      setResult(data);
    } catch (err) {
      setError("Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center px-4">
      <div className="w-full max-w-5xl text-center space-y-10">

        {/* Header */}
        <header className="space-y-4">
          <h1 className="text-5xl font-bold text-white font-serif">
            AI Business-in-a-Box Agent
          </h1>
          <p className="text-lg text-slate-300 max-w-3xl mx-auto leading-relaxed">
            Generate professional market research, branding, execution plans,
            and business strategies tailored to your idea and target location.
          </p>
        </header>

        {/* Input Section */}
        <section className="bg-white rounded-2xl shadow-xl p-8 max-w-3xl mx-auto">
          <InputForm onSubmit={handleGenerate} />
        </section>

        {/* Loading */}
        {loading && (
          <div className="flex flex-col items-center gap-3">
            <div className="w-10 h-10 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
            <p className="text-slate-300">Generating your business plan...</p>
          </div>
        )}

        {/* Error */}
        {error && (
          <div className="bg-red-100 text-red-700 px-4 py-3 rounded-lg max-w-xl mx-auto">
            {error}
          </div>
        )}

        {/* Results */}
        {result && <ResultDisplay result={result} />}
      </div>
    </div>
  );
};

export default Home;