import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { registerUser } from "../services/api";

const FIELDS = [
  { name: "name_surname", label: "Ad Soyad", type: "text" },
  { name: "email", label: "E-Posta", type: "email" },
  { name: "password", label: "Şifre", type: "password", minLength: 6 },
  { name: "department", label: "Bölüm", type: "text" },
  // Maximum can be 12 if we take students that pursue a master's degree
  {
    name: "semester",
    label: "Dönem",
    type: "number",
    min: 1,
    max: 8,
    placeholder: "1-8",
  },
];

export default function RegisterPage() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    name_surname: "",
    email: "",
    password: "",
    department: "",
    semester: "",
  });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  function handleChange(e) {
    const { name, value } = e.target;
    setForm((prev) => ({ ...prev, [name]: value }));
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      await registerUser({ ...form, semester: Number(form.semester) });
      navigate("/login");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  // This area probably handled via AI
  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-950 text-slate-100 p-4">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-md space-y-4 rounded-xl border border-slate-800 bg-slate-900 p-6"
      >
        <h1 className="text-2xl font-semibold">Kayıt Ol</h1>

        {error && (
          <p className="rounded border border-red-500/40 bg-red-500/10 px-3 py-2 text-sm text-red-300">
            {error}
          </p>
        )}

        {FIELDS.map(({ label, ...inputProps }) => (
          <div key={inputProps.name}>
            <label className="block text-sm mb-1" htmlFor={inputProps.name}>
              {label}
            </label>
            <input
              id={inputProps.name}
              required
              value={form[inputProps.name]}
              onChange={handleChange}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2"
              {...inputProps}
            />
          </div>
        ))}

        <button
          type="submit"
          disabled={loading}
          className="w-full rounded-lg bg-indigo-600 py-2 font-medium hover:bg-indigo-500 disabled:opacity-50"
        >
          {loading ? "..." : "Kayıt Ol"}
        </button>
        <p className="text-center text-sm text-slate-400">
          Zaten hesabım var{" "}
          <Link to="/login" className="text-indigo-400 hover:underline">
            Giriş Yap
          </Link>
        </p>
      </form>
    </div>
  );
}
