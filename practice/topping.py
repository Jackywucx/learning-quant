# 'if' use in 'for' loop

# 假设这是你今天选出来的准备买入的股票列表（目前是个空列表）
requested_tickers = []

# 直接把列表名作为条件进行测试
if requested_tickers:
    for ticker in requested_tickers:
        print(f'正在买入股：{ticker}')
    print('\n所有交易指令已发送！')
else:
    print('今天没有符合条件的股票，空仓休息。')