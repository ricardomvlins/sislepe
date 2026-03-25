"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

export default function Home() {
  const router = useRouter();
  const [user, setUser] = useState<any>(null);

  useEffect(() => {
    const token = localStorage.getItem("token");
    const storedUser = localStorage.getItem("user");

    if (!token || !storedUser) {
      router.push("/login");
      return;
    }

    setUser(JSON.parse(storedUser));
  }, []);

  if (!user) return null;

  return (
    <div className="flex h-screen bg-zinc-100">
      
      {/* Sidebar */}
      <aside className="w-64 bg-white shadow-md p-4 flex flex-col justify-between">
        <div>
          <h2 className="text-xl font-bold mb-6">SisLepe</h2>

          <nav className="flex flex-col gap-3">
            <button className="text-left hover:text-blue-600">
              Dashboard
            </button>

            <button className="text-left hover:text-blue-600">
              Usuários
            </button>

            {user.role === "admin" && (
              <button className="text-left text-blue-600 font-semibold">
                + Criar Usuário
              </button>
            )}
          </nav>
        </div>

        <button
          onClick={() => {
            localStorage.clear();
            router.push("/login");
          }}
          className="text-red-500 hover:text-red-700"
        >
          Sair
        </button>
      </aside>

      {/* Conteúdo principal */}
      <main className="flex-1 p-8">
        <h1 className="text-2xl font-bold mb-4">
          Bem-vindo, {user.nome_completo} 👋
        </h1>

        <p className="text-zinc-600">
          Seu gabinete: {user.gabinete}
        </p>

        <div className="mt-6 p-6 bg-white rounded shadow">
          <p>Área principal do sistema (dashboard)</p>
        </div>
      </main>
    </div>
  );
}
