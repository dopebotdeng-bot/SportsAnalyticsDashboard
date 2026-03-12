"""
Backtest Engine
"""
import pandas as pd
import numpy as np
from dataclasses import dataclass
from typing import List
from loguru import logger


@dataclass
class BacktestResult:
    total_trades: int
    total_pnl: float
    roi: float
    sharpe_ratio: float
    max_drawdown: float


class BacktestEngine:
    def __init__(self, initial_balance: float = 10000):
        self.initial_balance = initial_balance
    
    def run(self, data: pd.DataFrame, yes_threshold: float = 0.65, no_threshold: float = 0.35) -> BacktestResult:
        """執行回測"""
        balance = self.initial_balance
        trades = []
        equity = [balance]
        
        for _, row in data.iterrows():
            prob = row.get('probability', 0.5)
            outcome = row.get('outcome')
            
            # 產生信號
            if prob > yes_threshold:
                action = 'buy_yes'
            elif prob < no_threshold:
                action = 'buy_no'
            else:
                action = 'hold'
            
            if action != 'hold':
                cost = prob * 100 if action == 'buy_yes' else (1 - prob) * 100
                balance -= cost
                trades.append(action)
            
            # 結算
            if outcome:
                for t in trades:
                    if t == 'buy_yes' and outcome == 'yes':
                        balance += 100
                    elif t == 'buy_no' and outcome == 'no':
                        balance += 100
                trades = []
            
            equity.append(balance)
        
        # 計算指標
        equity = np.array(equity)
        returns = np.diff(equity) / equity[:-1]
        sharpe = np.mean(returns) / np.std(returns) * np.sqrt(252) if len(returns) > 0 else 0
        
        peak = np.maximum.accumulate(equity)
        drawdown = (peak - equity) / peak
        max_dd = np.max(drawdown) * 100
        
        return BacktestResult(
            total_trades=len(trades),
            total_pnl=balance - self.initial_balance,
            roi=(balance - self.initial_balance) / self.initial_balance * 100,
            sharpe_ratio=sharpe,
            max_drawdown=max_dd
        )


def baseline_strategy(probability, yes_threshold=0.65, no_threshold=0.35):
    """基線策略"""
    if probability > yes_threshold:
        return 'buy_yes'
    elif probability < no_threshold:
        return 'buy_no'
    return 'hold'
