from datetime import date, timedelta
from typing import List

from pydantic import BaseModel, Field

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field

from app.auth import get_current_user

router = APIRouter()
security = HTTPBearer(auto_error=False)


class AlertItem(BaseModel):
    title: str
    message: str
    severity: str = 'info'


class UpcomingInstallment(BaseModel):
    title: str
    due_date: date
    amount: float
    status: str = 'pending'


class ChartPoint(BaseModel):
    month: str
    income: float
    expenses: float


class DashboardSummary(BaseModel):
    available_balance: float = Field(..., description='Saldo disponível')
    monthly_spending: float = Field(..., description='Gasto total do mês')
    invested_total: float = Field(..., description='Total investido')
    current_assets: float = Field(..., description='Patrimônio atual')
    monthly_installments: int = Field(..., description='Parcelas deste mês')
    overdue_accounts: int = Field(..., description='Contas vencidas')
    upcoming_accounts: int = Field(..., description='Contas a vencer')
    dividends_received: float = Field(..., description='Dividendos recebidos')
    alerts: List[AlertItem] = Field(default_factory=list)
    upcoming_installments: List[UpcomingInstallment] = Field(default_factory=list)
    chart_data: List[ChartPoint] = Field(default_factory=list)


class PurchaseItem(BaseModel):
    id: int
    title: str
    category: str
    store: str
    amount: float
    installments: int
    status: str


class PurchaseInstallment(BaseModel):
    number: int
    amount: float
    due_date: date
    status: str
    paid_date: date | None = None


class PurchaseCreateRequest(BaseModel):
    title: str = Field(..., min_length=2)
    description: str | None = None
    category: str = Field(..., min_length=2)
    store: str = Field(..., min_length=2)
    amount: float = Field(..., gt=0)
    installments: int = Field(..., gt=0)
    purchase_date: date
    first_installment_date: date


class PurchaseResponse(BaseModel):
    id: int
    title: str
    category: str
    store: str
    amount: float
    installments: int
    status: str
    installments_list: List[PurchaseInstallment]


class PurchaseOverview(BaseModel):
    remaining_amount: float
    total_paid: float
    purchase_history: List[PurchaseResponse]
    future_installments: List[PurchaseInstallment]


class MonthlyEntry(BaseModel):
    month: str
    purchases: List[PurchaseItem]
    installments: List[PurchaseInstallment]
    expenses: float
    total_month: float


class MonthlyControlSummary(BaseModel):
    months: List[str]
    selected_month: str
    summary: MonthlyEntry


class InvestmentItem(BaseModel):
    id: int
    asset: str
    type: str
    amount: float
    performance: float


class InvestmentCreateRequest(BaseModel):
    asset: str = Field(..., min_length=2)
    type: str = Field(..., min_length=2)
    code: str | None = None
    quantity: float = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)
    purchase_date: date
    broker: str | None = None
    fees: float = Field(default=0.0)
    notes: str | None = None


class InvestmentResponse(BaseModel):
    id: int
    asset: str
    type: str
    code: str | None
    quantity: float
    unit_price: float
    invested_amount: float
    current_value: float
    average_price: float
    profit_loss: float
    profitability: float
    purchase_date: date
    broker: str | None
    fees: float
    notes: str | None


class DividendItem(BaseModel):
    id: int
    asset: str
    date: str
    amount: float
    source: str | None = None


class DividendCreateRequest(BaseModel):
    asset: str = Field(..., min_length=2)
    date: date
    amount: float = Field(..., gt=0)
    source: str | None = None


class GoalItem(BaseModel):
    id: int
    title: str
    target_amount: float
    current_amount: float
    deadline: date
    category: str
    notes: str | None = None
    progress_percentage: float


class GoalCreateRequest(BaseModel):
    title: str = Field(..., min_length=2)
    target_amount: float = Field(..., gt=0)
    current_amount: float = Field(..., ge=0)
    deadline: date
    category: str = Field(..., min_length=2)
    notes: str | None = None


class ReportSummary(BaseModel):
    monthly_income: float
    monthly_expenses: float
    net_balance: float
    top_category: str
    investment_performance: float


purchases_db: List[PurchaseResponse] = []
investments_db: List[InvestmentResponse] = []
dividends_db: List[DividendItem] = []
goals_db: List[GoalItem] = []


def get_authenticated_user(creds: HTTPAuthorizationCredentials | None = Depends(security)) -> dict:
    if not creds:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Missing token')
    return get_current_user(creds.credentials)


@router.get('/dashboard', response_model=DashboardSummary)
def get_dashboard_summary(user: dict = Depends(get_authenticated_user)) -> DashboardSummary:
    return DashboardSummary(
        available_balance=18450.75,
        monthly_spending=5280.9,
        invested_total=36200.0,
        current_assets=54650.75,
        monthly_installments=6,
        overdue_accounts=2,
        upcoming_accounts=5,
        dividends_received=890.4,
        alerts=[
            AlertItem(title='Meta de reserva', message='Você está em 47% da reserva de emergência.', severity='warning'),
            AlertItem(title='Vencimento próximo', message='2 parcelas vencem nos próximos 7 dias.', severity='info'),
        ],
        upcoming_installments=[
            UpcomingInstallment(title='Notebook', due_date=date(2026, 8, 10), amount=382.5),
            UpcomingInstallment(title='Cartão de crédito', due_date=date(2026, 8, 12), amount=420.0),
            UpcomingInstallment(title='Plano de saúde', due_date=date(2026, 8, 15), amount=89.0),
        ],
        chart_data=[
            ChartPoint(month='Jan', income=7200.0, expenses=4100.0),
            ChartPoint(month='Fev', income=7600.0, expenses=4300.0),
            ChartPoint(month='Mar', income=7900.0, expenses=4550.0),
            ChartPoint(month='Abr', income=8100.0, expenses=4700.0),
        ],
    )


@router.get('/purchases', response_model=List[PurchaseItem])
def list_purchases(user: dict = Depends(get_authenticated_user)) -> List[PurchaseItem]:
    return [
        PurchaseItem(id=1, title='Notebook', category='Tecnologia', store='Kabum', amount=4590.0, installments=12, status='Em dia'),
        PurchaseItem(id=2, title='Plano de saúde', category='Saúde', store='Unimed', amount=890.0, installments=1, status='Pendente'),
        PurchaseItem(id=3, title='Mesa de jantar', category='Casa', store='Tok&Stok', amount=3200.0, installments=6, status='Pago'),
    ]


@router.get('/purchases/overview', response_model=PurchaseOverview)
def get_purchase_overview(user: dict = Depends(get_authenticated_user)) -> PurchaseOverview:
    if not purchases_db:
        return PurchaseOverview(remaining_amount=0.0, total_paid=0.0, purchase_history=[], future_installments=[])

    total_paid = sum(purchase.amount for purchase in purchases_db if purchase.status == 'pago')
    future_installments = []
    for purchase in purchases_db:
        future_installments.extend(
            installment for installment in purchase.installments_list if installment.status != 'pago'
        )

    future_installments = sorted(future_installments, key=lambda item: item.due_date)
    remaining_amount = sum(installment.amount for installment in future_installments)
    return PurchaseOverview(
        remaining_amount=round(remaining_amount, 2),
        total_paid=round(total_paid, 2),
        purchase_history=purchases_db,
        future_installments=future_installments,
    )


@router.get('/monthly-control', response_model=MonthlyControlSummary)
def get_monthly_control(user: dict = Depends(get_authenticated_user)) -> MonthlyControlSummary:
    months = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
    selected_month = months[7]

    purchases = [
        PurchaseItem(id=1, title='Notebook', category='Tecnologia', store='Kabum', amount=4590.0, installments=12, status='Em dia'),
        PurchaseItem(id=2, title='Plano de saúde', category='Saúde', store='Unimed', amount=890.0, installments=1, status='Pendente'),
    ]
    installments = [
        PurchaseInstallment(number=1, amount=382.5, due_date=date(2026, 8, 10), status='pendente'),
        PurchaseInstallment(number=2, amount=420.0, due_date=date(2026, 8, 12), status='pendente'),
    ]
    expenses = 2800.0
    total_month = round(sum(item.amount for item in purchases) + sum(item.amount for item in installments) + expenses, 2)

    return MonthlyControlSummary(
        months=months,
        selected_month=selected_month,
        summary=MonthlyEntry(
            month=selected_month,
            purchases=purchases,
            installments=installments,
            expenses=expenses,
            total_month=total_month,
        ),
    )


@router.post('/purchases', response_model=PurchaseResponse)
def create_purchase(payload: PurchaseCreateRequest, user: dict = Depends(get_authenticated_user)) -> PurchaseResponse:
    installment_amount = round(payload.amount / payload.installments, 2)
    installments_list = []
    current_date = payload.first_installment_date
    for number in range(1, payload.installments + 1):
        installments_list.append(
            PurchaseInstallment(
                number=number,
                amount=installment_amount,
                due_date=current_date,
                status='pendente',
            )
        )
        current_date = current_date + timedelta(days=30)

    purchase = PurchaseResponse(
        id=len(purchases_db) + 1,
        title=payload.title,
        category=payload.category,
        store=payload.store,
        amount=payload.amount,
        installments=payload.installments,
        status='pendente',
        installments_list=installments_list,
    )
    purchases_db.append(purchase)
    return purchase


@router.get('/investments', response_model=List[InvestmentItem])
def list_investments(user: dict = Depends(get_authenticated_user)) -> List[InvestmentItem]:
    return [
        InvestmentItem(id=1, asset='VTI', type='ETF', amount=12500.0, performance=6.8),
        InvestmentItem(id=2, asset='PETR4', type='Ação', amount=6800.0, performance=2.3),
        InvestmentItem(id=3, asset='Tesouro Selic', type='Renda fixa', amount=9800.0, performance=4.5),
    ]


@router.post('/investments', response_model=InvestmentResponse)
def create_investment(payload: InvestmentCreateRequest, user: dict = Depends(get_authenticated_user)) -> InvestmentResponse:
    invested_amount = round(payload.quantity * payload.unit_price + payload.fees, 2)
    current_value = round(payload.quantity * (payload.unit_price * 1.08), 2)
    average_price = round(payload.unit_price, 2)
    profit_loss = round(current_value - invested_amount, 2)
    profitability = round((profit_loss / invested_amount) * 100, 2) if invested_amount else 0.0

    investment = InvestmentResponse(
        id=len(investments_db) + 1,
        asset=payload.asset,
        type=payload.type,
        code=payload.code,
        quantity=payload.quantity,
        unit_price=payload.unit_price,
        invested_amount=invested_amount,
        current_value=current_value,
        average_price=average_price,
        profit_loss=profit_loss,
        profitability=profitability,
        purchase_date=payload.purchase_date,
        broker=payload.broker,
        fees=payload.fees,
        notes=payload.notes,
    )
    investments_db.append(investment)
    return investment


@router.get('/dividends', response_model=List[DividendItem])
def list_dividends(user: dict = Depends(get_authenticated_user)) -> List[DividendItem]:
    if dividends_db:
        return dividends_db

    seed_dividends = [
        DividendItem(id=1, asset='VTI', date='2026-08-01', amount=145.8, source='ETF'),
        DividendItem(id=2, asset='PETR4', date='2026-08-03', amount=84.2, source='Ação'),
        DividendItem(id=3, asset='XPML11', date='2026-08-10', amount=120.4, source='FII'),
    ]
    dividends_db.extend(seed_dividends)
    return dividends_db


@router.post('/dividends', response_model=DividendItem)
def create_dividend(payload: DividendCreateRequest, user: dict = Depends(get_authenticated_user)) -> DividendItem:
    dividend = DividendItem(
        id=len(dividends_db) + 1,
        asset=payload.asset,
        date=payload.date.isoformat(),
        amount=round(payload.amount, 2),
        source=payload.source,
    )
    dividends_db.append(dividend)
    return dividend


@router.get('/goals', response_model=List[GoalItem])
def list_goals(user: dict = Depends(get_authenticated_user)) -> List[GoalItem]:
    if goals_db:
        return goals_db

    seed_goals = [
        GoalItem(
            id=1,
            title='Reserva de emergência',
            target_amount=20000.0,
            current_amount=9500.0,
            deadline=date(2026, 12, 31),
            category='Reserva',
            notes='Meta de segurança',
            progress_percentage=47.5,
        ),
        GoalItem(
            id=2,
            title='Troca de carro',
            target_amount=40000.0,
            current_amount=18200.0,
            deadline=date(2027, 6, 30),
            category='Investimento',
            notes='Objetivo de médio prazo',
            progress_percentage=45.5,
        ),
    ]
    goals_db.extend(seed_goals)
    return goals_db


@router.post('/goals', response_model=GoalItem)
def create_goal(payload: GoalCreateRequest, user: dict = Depends(get_authenticated_user)) -> GoalItem:
    progress_percentage = round((payload.current_amount / payload.target_amount) * 100, 2) if payload.target_amount else 0.0
    goal = GoalItem(
        id=len(goals_db) + 1,
        title=payload.title,
        target_amount=round(payload.target_amount, 2),
        current_amount=round(payload.current_amount, 2),
        deadline=payload.deadline,
        category=payload.category,
        notes=payload.notes,
        progress_percentage=progress_percentage,
    )
    goals_db.append(goal)
    return goal


@router.get('/reports', response_model=ReportSummary)
def get_reports(user: dict = Depends(get_authenticated_user)) -> ReportSummary:
    return ReportSummary(
        monthly_income=7840.5,
        monthly_expenses=5280.9,
        net_balance=2559.6,
        top_category='Tecnologia',
        investment_performance=6.8,
    )
