import math

# ── Parâmetros do experimento (extraídos do relatório) ────────────────────────
m = 2.16e-5      # massa de cada lâmina (kg)  — Seção 4.3
L = 0.05         # comprimento da lâmina (m)  — 5,0 cm
g = 9.8          # aceleração gravitacional (m/s²)
k = 8.99e9       # constante de Coulomb (N·m²/C²)

# ── Equação (4.7) do relatório ────────────────────────────────────────────────
# q = sqrt( 4 * m * g * L² * tan(θ) * sen²(θ) / k )
# θ em radianos, sendo θ = ângulo de CADA lâmina com a vertical
# O aplicativo mede o ângulo TOTAL entre as duas lâminas (α)
# portanto θ = α / 2

def calcular_carga(alpha_graus):
    """Recebe o ângulo total α em graus (medido pelo aplicativo)
       e retorna a carga q em Coulombs."""
    theta = math.radians(alpha_graus / 2)   # metade do ângulo total → ângulo de cada lâmina
    q2 = (4 * m * g * L**2 * math.tan(theta) * math.sin(theta)**2) / k
    q  = math.sqrt(q2)
    return q

# ── Interface via terminal ────────────────────────────────────────────────────
print("=" * 52)
print("  CALCULADORA DE CARGA — ELETROSCÓPIO CASEIRO")
print("=" * 52)
print(f"  m = {m:.2e} kg  |  L = {L*100:.1f} cm  |  g = {g} m/s²")
print(f"  k = {k:.2e} N·m²/C²")
print("-" * 52)
print("  Digite o ângulo TOTAL entre as lâminas (graus)")
print("  O ângulo é o medido pelo aplicativo no celular.")
print("  Digite 0 ou pressione Ctrl+C para sair.")
print("=" * 52)

medicoes = []

while True:
    try:
        entrada = input("\n  Ângulo total α (°): ").strip()

        if entrada == "0" or entrada == "":
            break

        if "," in entrada:
            partes = entrada.split(",")
            graus = int(float(partes[0]))
            minutos = float(partes[1])
            alpha = graus + minutos / 60
            alpha_str = f"{graus}º {int(minutos)}'"
        else:
            alpha = float(entrada)
            graus = int(alpha)
            minutos = (alpha - graus) * 60
            alpha_str = f"{graus}º {int(round(minutos))}'"

        if alpha <= 0 or alpha >= 180:
            print("  ⚠ Ângulo inválido. Digite um valor entre 0° e 180°.")
            continue

        q = calcular_carga(alpha)
        medicoes.append((alpha_str, alpha, q))

        print(f"  ✔  α = {alpha_str}  →  q = {q:.4e} C  ({q*1e8:.4f} × 10⁻⁸ C)")

    except ValueError:
        print("  ⚠ Entrada inválida. Digite apenas números.")
    except KeyboardInterrupt:
        break

# ── Resumo final ──────────────────────────────────────────────────────────────
if medicoes:
    print("\n" + "=" * 52)
    print("  RESUMO DAS MEDIÇÕES")
    print("=" * 52)
    print(f"  {'Nº':<4} {'α (°)':<10} {'q (C)':<20} {'q (×10⁻⁸ C)':<15}")
    print("-" * 52)
    for i, (a_str, a, q) in enumerate(medicoes, 1):
        print(f"  {i:<4} {a_str:<12} {q:<20.4e} {q*1e8:<15.4f}")

    cargas = [q for _, _, q in medicoes]
    media  = sum(cargas) / len(cargas)
    desvio = math.sqrt(sum((q - media)**2 for q in cargas) / len(cargas))

    print("-" * 52)
    print(f"  Nº de medições : {len(medicoes)}")
    print(f"  Carga média    : {media:.4e} C  ({media*1e8:.4f} × 10⁻⁸ C)")
    print(f"  Desvio padrão  : {desvio:.4e} C  ({desvio*1e8:.4f} × 10⁻⁸ C)")
    print("=" * 52)

    # ── Salvar em TXT ─────────────────────────────────────────────────────────
    nome_arquivo = "medicoes.txt"
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        for a_str, a, q in medicoes:
            f.write(f"{a_str}    {q:.4e}\n")
    print(f"\n  Medições salvas em '{nome_arquivo}'.")
