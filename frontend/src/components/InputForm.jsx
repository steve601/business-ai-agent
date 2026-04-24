import { useState } from "react";

const InputForm = ({ onSubmit }) => {
  const [message, setMessage] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!message.trim()) return;
    onSubmit(message);
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="flex flex-col gap-6 w-full text-left"
    >
      <div className="w-full">
        <label className="text-lg font-semibold text-slate-800">
          Describe Your Business Idea
        </label>

        <textarea
          rows={5}
          placeholder="e.g. I want to start a laundry business..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          className="w-full px-5 py-4 border border-slate-300 rounded-xl text-slate-800 focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <button
        type="submit"
        disabled={!message.trim()}
        className="w-full py-4 bg-slate-900 text-white text-lg font-semibold rounded-xl hover:bg-blue-600 transition"
      >
        Generate Business Plan
      </button>

      <p className="text-sm text-slate-500 tracking-wide text-center">
        Powered by Advanced AI Intelligence
      </p>
    </form>
  );
};

export default InputForm;
