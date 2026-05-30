# use all ch5 knowleage

# 假设这是你程序今天要处理的股票代码列表，其中混入了一个管理员测试代码
tickers = ['aapl', 'msft', 'admin', 'tsla']

# 1. 检查列表是否为空
if tickers:
    for ticker in tickers:
        if ticker == 'admin':
            print("管理员登录成功！正在检查系统状态...")
        else:
            print(f"Hello,正在拉取{ticker.upper()}的市场数据.")
else:
    print("没有股票代码需要处理，程序结束。")