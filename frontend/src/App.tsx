import { useEffect, useState } from 'react'
import './App.css'

type AuthState = {
  name: string
  email: string
}

type AlertItem = {
  title: string
  message: string
  severity: string
}

type UpcomingInstallment = {
  title: string
  due_date: string
  amount: number
  status: string
}

type ChartPoint = {
  month: string
  income: number
  expenses: number
}

type DashboardSummary = {
  available_balance: number
  monthly_spending: number
  invested_total: number
  current_assets: number
  monthly_installments: number
  overdue_accounts: number
  upcoming_accounts: number
  dividends_received: number
  alerts: AlertItem[]
  upcoming_installments: UpcomingInstallment[]
  chart_data: ChartPoint[]
}

type PurchaseItem = {
  id: number
  title: string
  category: string
  store: string
  amount: number
  installments: number
  status: string
}

type InvestmentItem = {
  id: number
  asset: string
  type: string
  amount: number
  performance: number
}

type DividendItem = {
  id: number
  asset: string
  date: string
  amount: number
}

type GoalItem = {
  id: number
  title: string
  target_amount: number
  current_amount: number
  deadline: string
  category: string
  notes: string | null
  progress_percentage: number
}

type ReportSummary = {
  monthly_income: number
  monthly_expenses: number
  net_balance: number
  top_category: string
  investment_performance: number
}

type Installment = {
  number: number
  amount: number
  due_date: string
  status: string
}

type PurchaseDraft = {
  id: number
  title: string
  category: string
  store: string
  amount: number
  installments: number
  status: string
  installments_list: Installment[]
}

type PurchaseOverview = {
  remaining_amount: number
  total_paid: number
  purchase_history: PurchaseDraft[]
  future_installments: Installment[]
}

type MonthlyEntry = {
  month: string
  purchases: PurchaseItem[]
  installments: Installment[]
  expenses: number
  total_month: number
}

type MonthlyControlSummary = {
  months: string[]
  selected_month: string
  summary: MonthlyEntry
}

type InvestmentDraft = {
  id: number
  asset: string
  type: string
  code: string | null
  quantity: number
  unit_price: number
  invested_amount: number
  current_value: number
  average_price: number
  profit_loss: number
  profitability: number
  purchase_date: string
  broker: string | null
  fees: number
  notes: string | null
}

function formatCurrency(value: number) {
  return new Intl.NumberFormat('pt-BR', {
    style: 'currency',
    currency: 'BRL',
  }).format(value)
}

function formatDate(value: string) {
  return new Date(value).toLocaleDateString('pt-BR', {
    day: '2-digit',
    month: 'short',
  })
}

function App() {
  const [summary, setSummary] = useState<DashboardSummary | null>(null)
  const [purchases, setPurchases] = useState<PurchaseItem[]>([])
  const [investments, setInvestments] = useState<InvestmentItem[]>([])
  const [dividends, setDividends] = useState<DividendItem[]>([])
  const [auth, setAuth] = useState<AuthState | null>(null)
  const [mode, setMode] = useState<'login' | 'register'>('login')
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [purchaseDraft, setPurchaseDraft] = useState<PurchaseDraft | null>(null)
  const [purchaseOverview, setPurchaseOverview] = useState<PurchaseOverview | null>(null)
  const [monthlyControl, setMonthlyControl] = useState<MonthlyControlSummary | null>(null)
  const [selectedMonth, setSelectedMonth] = useState('')
  const [title, setTitle] = useState('')
  const [category, setCategory] = useState('')
  const [store, setStore] = useState('')
  const [amount, setAmount] = useState('')
  const [installments, setInstallments] = useState('')
  const [purchaseDate, setPurchaseDate] = useState('')
  const [firstInstallmentDate, setFirstInstallmentDate] = useState('')
  const [investmentDraft, setInvestmentDraft] = useState<InvestmentDraft | null>(null)
  const [investmentAsset, setInvestmentAsset] = useState('')
  const [investmentType, setInvestmentType] = useState('')
  const [investmentCode, setInvestmentCode] = useState('')
  const [investmentQuantity, setInvestmentQuantity] = useState('')
  const [investmentUnitPrice, setInvestmentUnitPrice] = useState('')
  const [investmentFees, setInvestmentFees] = useState('0')
  const [investmentBroker, setInvestmentBroker] = useState('')
  const [investmentDate, setInvestmentDate] = useState('')
  const [dividendAsset, setDividendAsset] = useState('')
  const [dividendDate, setDividendDate] = useState('')
  const [dividendAmount, setDividendAmount] = useState('')
  const [dividendSource, setDividendSource] = useState('')
  const [goals, setGoals] = useState<GoalItem[]>([])
  const [reports, setReports] = useState<ReportSummary | null>(null)
  const [goalTitle, setGoalTitle] = useState('')
  const [goalTargetAmount, setGoalTargetAmount] = useState('')
  const [goalCurrentAmount, setGoalCurrentAmount] = useState('')
  const [goalDeadline, setGoalDeadline] = useState('')
  const [goalCategory, setGoalCategory] = useState('')
  const [goalNotes, setGoalNotes] = useState('')

  const token = localStorage.getItem('noa-token')
  const displayedMonthSummary = monthlyControl?.summary
    ? { ...monthlyControl.summary, month: selectedMonth || monthlyControl.summary.month }
    : null

  useEffect(() => {
    if (!token) {
      return
    }

    const fetchData = async () => {
      const [summaryRes, purchasesRes, investmentsRes, dividendsRes, goalsRes, reportsRes] = await Promise.all([
        fetch('http://127.0.0.1:8000/dashboard', {
          headers: { Authorization: `Bearer ${token}` },
        }),
        fetch('http://127.0.0.1:8000/purchases', {
          headers: { Authorization: `Bearer ${token}` },
        }),
        fetch('http://127.0.0.1:8000/investments', {
          headers: { Authorization: `Bearer ${token}` },
        }),
        fetch('http://127.0.0.1:8000/dividends', {
          headers: { Authorization: `Bearer ${token}` },
        }),
        fetch('http://127.0.0.1:8000/goals', {
          headers: { Authorization: `Bearer ${token}` },
        }),
        fetch('http://127.0.0.1:8000/reports', {
          headers: { Authorization: `Bearer ${token}` },
        }),
      ])

      if (summaryRes.ok) {
        setSummary(await summaryRes.json())
      }
      if (purchasesRes.ok) {
        setPurchases(await purchasesRes.json())
      }
      if (token) {
        const overviewRes = await fetch('http://127.0.0.1:8000/purchases/overview', {
          headers: { Authorization: `Bearer ${token}` },
        })
        if (overviewRes.ok) {
          setPurchaseOverview(await overviewRes.json())
        }
        const monthlyRes = await fetch('http://127.0.0.1:8000/monthly-control', {
          headers: { Authorization: `Bearer ${token}` },
        })
        if (monthlyRes.ok) {
          const monthlyData = await monthlyRes.json()
          setMonthlyControl(monthlyData)
          setSelectedMonth(monthlyData.selected_month)
        }
      }
      if (investmentsRes.ok) {
        setInvestments(await investmentsRes.json())
      }
      if (dividendsRes.ok) {
        setDividends(await dividendsRes.json())
      }
      if (goalsRes.ok) {
        setGoals(await goalsRes.json())
      }
      if (reportsRes.ok) {
        setReports(await reportsRes.json())
      }
    }

    fetchData()
  }, [token])

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    setError('')

    const endpoint = mode === 'register' ? '/auth/register' : '/auth/login'
    const response = await fetch(`http://127.0.0.1:8000${endpoint}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name, email, password }),
    })

    const data = await response.json()
    if (!response.ok) {
      setError(data.detail || 'Não foi possível concluir a operação')
      return
    }

    localStorage.setItem('noa-token', data.access_token)
    setAuth(data.user)
  }

  const logout = () => {
    localStorage.removeItem('noa-token')
    setAuth(null)
    setSummary(null)
    setPurchases([])
    setInvestments([])
    setDividends([])
    setGoals([])
    setReports(null)
  }

  const handlePurchaseSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    if (!token) {
      return
    }

    const response = await fetch('http://127.0.0.1:8000/purchases', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        title,
        category,
        store,
        amount: Number(amount),
        installments: Number(installments),
        purchase_date: purchaseDate,
        first_installment_date: firstInstallmentDate,
      }),
    })

    const data = await response.json()
    if (response.ok) {
      setPurchaseDraft(data)
      const overviewRes = await fetch('http://127.0.0.1:8000/purchases/overview', {
        headers: { Authorization: `Bearer ${token}` },
      })
      if (overviewRes.ok) {
        setPurchaseOverview(await overviewRes.json())
      }
      setPurchases((current) => [
        { id: data.id, title: data.title, category: data.category, store: data.store, amount: data.amount, installments: data.installments, status: data.status },
        ...current,
      ])
      setTitle('')
      setCategory('')
      setStore('')
      setAmount('')
      setInstallments('')
      setPurchaseDate('')
      setFirstInstallmentDate('')
    }
  }

  const handleInvestmentSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    if (!token) {
      return
    }

    const response = await fetch('http://127.0.0.1:8000/investments', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        asset: investmentAsset,
        type: investmentType,
        code: investmentCode || null,
        quantity: Number(investmentQuantity),
        unit_price: Number(investmentUnitPrice),
        purchase_date: investmentDate,
        broker: investmentBroker || null,
        fees: Number(investmentFees),
      }),
    })

    const data = await response.json()
    if (response.ok) {
      setInvestmentDraft(data)
      setInvestments((current) => [
        { id: data.id, asset: data.asset, type: data.type, amount: data.current_value, performance: data.profitability },
        ...current,
      ])
      setInvestmentAsset('')
      setInvestmentType('')
      setInvestmentCode('')
      setInvestmentQuantity('')
      setInvestmentUnitPrice('')
      setInvestmentFees('0')
      setInvestmentBroker('')
      setInvestmentDate('')
    }
  }

  const handleDividendSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    if (!token) {
      return
    }

    const response = await fetch('http://127.0.0.1:8000/dividends', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        asset: dividendAsset,
        date: dividendDate,
        amount: Number(dividendAmount),
        source: dividendSource || null,
      }),
    })

    const data = await response.json()
    if (response.ok) {
      setDividends((current) => [
        { id: data.id, asset: data.asset, date: data.date, amount: data.amount },
        ...current,
      ])
      setDividendAsset('')
      setDividendDate('')
      setDividendAmount('')
      setDividendSource('')
    }
  }

  const handleGoalSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    if (!token) {
      return
    }

    const response = await fetch('http://127.0.0.1:8000/goals', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        title: goalTitle,
        target_amount: Number(goalTargetAmount),
        current_amount: Number(goalCurrentAmount),
        deadline: goalDeadline,
        category: goalCategory,
        notes: goalNotes || null,
      }),
    })

    const data = await response.json()
    if (response.ok) {
      setGoals((current) => [
        { ...data },
        ...current,
      ])
      setGoalTitle('')
      setGoalTargetAmount('')
      setGoalCurrentAmount('')
      setGoalDeadline('')
      setGoalCategory('')
      setGoalNotes('')
    }
  }

  if (!auth && !token) {
    return (
      <div className="auth-shell">
        <form className="auth-card" onSubmit={handleSubmit}>
          <h1>NOA Finance</h1>
          <p>Entre para acessar o painel financeiro</p>
          {mode === 'register' && (
            <input
              value={name}
              onChange={(event) => setName(event.target.value)}
              placeholder="Seu nome"
              required
            />
          )}
          <input value={email} onChange={(event) => setEmail(event.target.value)} placeholder="E-mail" type="email" required />
          <input value={password} onChange={(event) => setPassword(event.target.value)} placeholder="Senha" type="password" required />
          {error && <span className="error">{error}</span>}
          <button type="submit">{mode === 'register' ? 'Criar conta' : 'Entrar'}</button>
          <button type="button" className="link-button" onClick={() => setMode(mode === 'login' ? 'register' : 'login')}>
            {mode === 'login' ? 'Criar conta' : 'Já tenho conta'}
          </button>
        </form>
      </div>
    )
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div>
          <h1>NOA Finance</h1>
          <p>Controle financeiro completo</p>
        </div>
        <nav>
          <a href="#">Dashboard</a>
          <a href="#">Minhas Compras</a>
          <a href="#">Compras de Terceiros</a>
          <a href="#">Investimentos</a>
          <a href="#">Dividendos</a>
          <a href="#">Relatórios</a>
        </nav>
      </aside>

      <main className="main-panel">
        <header className="topbar">
          <div>
            <p className="eyebrow">Painel principal</p>
            <h2>Visão financeira consolidada</h2>
            <p className="user-name">Olá, {auth?.name || 'usuário'}</p>
          </div>
          <div className="topbar-actions">
            <button type="button">+ Nova compra</button>
            <button type="button" className="secondary" onClick={logout}>Sair</button>
          </div>
        </header>

        <section className="cards-grid">
          <article className="card highlight">
            <p>Saldo</p>
            <strong>{summary ? formatCurrency(summary.available_balance) : '—'}</strong>
            <span>Disponível para uso</span>
          </article>
          <article className="card">
            <p>Gastos do mês</p>
            <strong>{summary ? formatCurrency(summary.monthly_spending) : '—'}</strong>
            <span>{summary?.monthly_installments ?? 0} parcelas no ciclo</span>
          </article>
          <article className="card">
            <p>Investimentos</p>
            <strong>{summary ? formatCurrency(summary.invested_total) : '—'}</strong>
            <span>{summary ? `${summary.upcoming_accounts} próximos vencimentos` : '—'}</span>
          </article>
          <article className="card">
            <p>Patrimônio</p>
            <strong>{summary ? formatCurrency(summary.current_assets) : '—'}</strong>
            <span>{summary ? formatCurrency(summary.dividends_received) : '—'} em dividendos</span>
          </article>
          <article className="card">
            <p>Dividendos</p>
            <strong>{summary ? formatCurrency(summary.dividends_received) : '—'}</strong>
            <span>{summary ? `${summary.overdue_accounts} contas em atraso` : '—'}</span>
          </article>
          <article className="card">
            <p>Parcelas</p>
            <strong>{summary ? summary.monthly_installments : '—'}</strong>
            <span>Resumo de vencimentos</span>
          </article>
        </section>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-header">
              <h3>Resumo financeiro</h3>
              <span>Fluxo mensal</span>
            </div>
            <div className="chart-card">
              {summary?.chart_data?.map((point) => {
                const maxValue = Math.max(...(summary?.chart_data ?? []).map((item) => item.income + item.expenses))
                const incomeHeight = (point.income / maxValue) * 100
                const expenseHeight = (point.expenses / maxValue) * 100
                return (
                  <div key={point.month} className="bar-group">
                    <div className="bar-stack">
                      <div className="bar income" style={{ height: `${incomeHeight}%` }} />
                      <div className="bar expense" style={{ height: `${expenseHeight}%` }} />
                    </div>
                    <span>{point.month}</span>
                  </div>
                )
              })}
            </div>
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Alertas</h3>
              <span>O que merece atenção</span>
            </div>
            <ul>
              {summary?.alerts?.map((alert) => (
                <li key={alert.title}>
                  <div>
                    <strong>{alert.title}</strong>
                    <p>{alert.message}</p>
                  </div>
                  <div className={`pill ${alert.severity === 'warning' ? 'positive' : ''}`}>{alert.severity}</div>
                </li>
              ))}
            </ul>
          </article>
        </section>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-header">
              <h3>Próximos vencimentos</h3>
              <span>Planejamento financeiro</span>
            </div>
            <ul>
              {summary?.upcoming_installments?.map((item) => (
                <li key={`${item.title}-${item.due_date}`}>
                  <div>
                    <strong>{item.title}</strong>
                    <p>{formatDate(item.due_date)}</p>
                  </div>
                  <div className="pill">{formatCurrency(item.amount)}</div>
                </li>
              ))}
            </ul>
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Resumo financeiro</h3>
              <span>Visão consolidada</span>
            </div>
            <ul>
              <li>
                <div>
                  <strong>Receitas previstas</strong>
                  <p>{summary ? formatCurrency(summary.current_assets - summary.monthly_spending) : '—'}</p>
                </div>
              </li>
              <li>
                <div>
                  <strong>Despesas pendentes</strong>
                  <p>{summary ? formatCurrency(summary.monthly_spending * 0.35) : '—'}</p>
                </div>
              </li>
              <li>
                <div>
                  <strong>Saldo consolidado</strong>
                  <p>{summary ? formatCurrency(summary.available_balance + summary.invested_total) : '—'}</p>
                </div>
              </li>
            </ul>
          </article>
        </section>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-header">
              <h3>Cadastrar compra</h3>
              <span>Geração automática de parcelas</span>
            </div>
            <form className="purchase-form" onSubmit={handlePurchaseSubmit}>
              <input value={title} onChange={(event) => setTitle(event.target.value)} placeholder="Nome da compra" required />
              <input value={category} onChange={(event) => setCategory(event.target.value)} placeholder="Categoria" required />
              <input value={store} onChange={(event) => setStore(event.target.value)} placeholder="Loja" required />
              <input value={amount} onChange={(event) => setAmount(event.target.value)} placeholder="Valor total" type="number" step="0.01" required />
              <input value={installments} onChange={(event) => setInstallments(event.target.value)} placeholder="Quantidade de parcelas" type="number" required />
              <input value={purchaseDate} onChange={(event) => setPurchaseDate(event.target.value)} placeholder="Data da compra" type="date" required />
              <input value={firstInstallmentDate} onChange={(event) => setFirstInstallmentDate(event.target.value)} placeholder="Primeira parcela" type="date" required />
              <button type="submit">Salvar compra</button>
            </form>
            {purchaseDraft && (
              <div className="preview-box">
                <h4>Parcelas geradas</h4>
                <ul>
                  {purchaseDraft.installments_list.map((installment) => (
                    <li key={installment.number}>
                      <span>Parcela {installment.number}</span>
                      <span>{formatCurrency(installment.amount)}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Controle mensal</h3>
              <span>Selecione um mês para ver o resumo</span>
            </div>
            <div className="month-nav">
              {monthlyControl?.months?.map((month) => (
                <button
                  key={month}
                  type="button"
                  className={`month-chip ${selectedMonth === month ? 'active' : ''}`}
                  onClick={() => setSelectedMonth(month)}
                >
                  {month}
                </button>
              ))}
            </div>
            {displayedMonthSummary && (
              <ul>
                <li>
                  <div>
                    <strong>{displayedMonthSummary.month}</strong>
                    <p>{displayedMonthSummary.purchases.length} compras • {displayedMonthSummary.installments.length} parcelas</p>
                  </div>
                  <div className="pill">{formatCurrency(displayedMonthSummary.total_month)}</div>
                </li>
                <li>
                  <div>
                    <strong>Gastos</strong>
                    <p>{formatCurrency(displayedMonthSummary.expenses)}</p>
                  </div>
                </li>
                <li>
                  <div>
                    <strong>Total do mês</strong>
                    <p>{formatCurrency(displayedMonthSummary.total_month)}</p>
                  </div>
                </li>
              </ul>
            )}
          </article>
        </section>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-header">
              <h3>Resumo de compras</h3>
              <span>Valor restante e histórico</span>
            </div>
            <ul>
              <li>
                <div>
                  <strong>Quanto falta pagar</strong>
                  <p>{purchaseOverview ? formatCurrency(purchaseOverview.remaining_amount) : '—'}</p>
                </div>
              </li>
              <li>
                <div>
                  <strong>Total já pago</strong>
                  <p>{purchaseOverview ? formatCurrency(purchaseOverview.total_paid) : '—'}</p>
                </div>
              </li>
              <li>
                <div>
                  <strong>Histórico</strong>
                  <p>{purchaseOverview?.purchase_history?.length ?? 0} compras registradas</p>
                </div>
              </li>
            </ul>
          </article>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-header">
              <h3>Parcelas futuras</h3>
              <span>O que vence nos próximos meses</span>
            </div>
            <ul>
              {purchaseOverview?.future_installments?.map((installment) => (
                <li key={`${installment.number}-${installment.due_date}`}>
                  <div>
                    <strong>Parcela {installment.number}</strong>
                    <p>{formatDate(installment.due_date)}</p>
                  </div>
                  <div className="pill">{formatCurrency(installment.amount)}</div>
                </li>
              ))}
            </ul>
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Últimas compras</h3>
              <span>Parceladas e recorrentes</span>
            </div>
            <ul>
              {purchases.map((purchase) => (
                <li key={purchase.id}>
                  <div>
                    <strong>{purchase.title}</strong>
                    <p>{purchase.category} • {purchase.store}</p>
                  </div>
                  <div className="pill">{purchase.installments}x</div>
                </li>
              ))}
            </ul>
          </article>
        </section>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-header">
              <h3>Cadastrar investimento</h3>
              <span>Calcule rentabilidade e patrimônio</span>
            </div>
            <form className="purchase-form" onSubmit={handleInvestmentSubmit}>
              <input value={investmentAsset} onChange={(event) => setInvestmentAsset(event.target.value)} placeholder="Ativo" required />
              <input value={investmentType} onChange={(event) => setInvestmentType(event.target.value)} placeholder="Tipo" required />
              <input value={investmentCode} onChange={(event) => setInvestmentCode(event.target.value)} placeholder="Código" />
              <input value={investmentQuantity} onChange={(event) => setInvestmentQuantity(event.target.value)} placeholder="Quantidade" type="number" step="0.01" required />
              <input value={investmentUnitPrice} onChange={(event) => setInvestmentUnitPrice(event.target.value)} placeholder="Preço unitário" type="number" step="0.01" required />
              <input value={investmentFees} onChange={(event) => setInvestmentFees(event.target.value)} placeholder="Taxas" type="number" step="0.01" />
              <input value={investmentBroker} onChange={(event) => setInvestmentBroker(event.target.value)} placeholder="Corretora" />
              <input value={investmentDate} onChange={(event) => setInvestmentDate(event.target.value)} placeholder="Data" type="date" required />
              <button type="submit">Salvar investimento</button>
            </form>
            {investmentDraft && (
              <div className="preview-box">
                <h4>Métricas calculadas</h4>
                <ul>
                  <li><span>Valor investido</span><span>{formatCurrency(investmentDraft.invested_amount)}</span></li>
                  <li><span>Patrimônio</span><span>{formatCurrency(investmentDraft.current_value)}</span></li>
                  <li><span>Lucro/Prejuízo</span><span>{formatCurrency(investmentDraft.profit_loss)}</span></li>
                  <li><span>Rentabilidade</span><span>{investmentDraft.profitability}%</span></li>
                </ul>
              </div>
            )}
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Últimos investimentos</h3>
              <span>Rendimento e carteira</span>
            </div>
            <ul>
              {investments.map((investment) => (
                <li key={investment.id}>
                  <div>
                    <strong>{investment.asset}</strong>
                    <p>{investment.type}</p>
                  </div>
                  <div className="pill positive">{investment.performance}%</div>
                </li>
              ))}
            </ul>
          </article>
        </section>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-header">
              <h3>Registrar dividendos</h3>
              <span>Cadastre recebimentos e acompanhe o fluxo</span>
            </div>
            <form className="purchase-form" onSubmit={handleDividendSubmit}>
              <input value={dividendAsset} onChange={(event) => setDividendAsset(event.target.value)} placeholder="Ativo" required />
              <input value={dividendDate} onChange={(event) => setDividendDate(event.target.value)} placeholder="Data" type="date" required />
              <input value={dividendAmount} onChange={(event) => setDividendAmount(event.target.value)} placeholder="Valor recebido" type="number" step="0.01" required />
              <input value={dividendSource} onChange={(event) => setDividendSource(event.target.value)} placeholder="Origem" />
              <button type="submit">Salvar dividendo</button>
            </form>
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Dividendos recebidos</h3>
              <span>Distribuições recentes</span>
            </div>
            <ul>
              {dividends.map((dividend) => (
                <li key={dividend.id}>
                  <div>
                    <strong>{dividend.asset}</strong>
                    <p>{dividend.date}</p>
                  </div>
                  <div className="pill">{formatCurrency(dividend.amount)}</div>
                </li>
              ))}
            </ul>
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Relatórios do mês</h3>
              <span>Resumo financeiro</span>
            </div>
            {reports ? (
              <ul>
                <li>
                  <div>
                    <strong>Receita mensal</strong>
                    <p>{formatCurrency(reports.monthly_income)}</p>
                  </div>
                </li>
                <li>
                  <div>
                    <strong>Despesas mensais</strong>
                    <p>{formatCurrency(reports.monthly_expenses)}</p>
                  </div>
                </li>
                <li>
                  <div>
                    <strong>Saldo líquido</strong>
                    <p>{formatCurrency(reports.net_balance)}</p>
                  </div>
                </li>
                <li>
                  <div>
                    <strong>Categoria principal</strong>
                    <p>{reports.top_category}</p>
                  </div>
                </li>
                <li>
                  <div>
                    <strong>Desempenho dos investimentos</strong>
                    <p>{reports.investment_performance}%</p>
                  </div>
                </li>
              </ul>
            ) : (
              <p>Carregando relatório...</p>
            )}
          </article>

          <article className="panel">
            <div className="panel-header">
              <h3>Metas financeiras</h3>
              <span>Objetivos e evolução</span>
            </div>
            <form className="purchase-form" onSubmit={handleGoalSubmit}>
              <input value={goalTitle} onChange={(event) => setGoalTitle(event.target.value)} placeholder="Título da meta" required />
              <input value={goalTargetAmount} onChange={(event) => setGoalTargetAmount(event.target.value)} placeholder="Valor alvo" type="number" step="0.01" required />
              <input value={goalCurrentAmount} onChange={(event) => setGoalCurrentAmount(event.target.value)} placeholder="Valor atual" type="number" step="0.01" required />
              <input value={goalDeadline} onChange={(event) => setGoalDeadline(event.target.value)} placeholder="Prazo" type="date" required />
              <input value={goalCategory} onChange={(event) => setGoalCategory(event.target.value)} placeholder="Categoria" required />
              <input value={goalNotes} onChange={(event) => setGoalNotes(event.target.value)} placeholder="Observações" />
              <button type="submit">Salvar meta</button>
            </form>
            <ul>
              {goals.map((goal) => (
                <li key={goal.id}>
                  <div>
                    <strong>{goal.title}</strong>
                    <p>{goal.category} • {goal.deadline}</p>
                  </div>
                  <div className="pill">{goal.progress_percentage}%</div>
                </li>
              ))}
            </ul>
          </article>
        </section>
      </main>
    </div>
  )
}

export default App
