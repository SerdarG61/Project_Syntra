
-- Maak database aan
CREATE SCHEMA IF NOT EXISTS monitron;


-- Tabel: user_detail
CREATE TABLE user_detail (
    user_detail_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    street_name VARCHAR(100),
    house_number VARCHAR(20),
    city VARCHAR(50),
    zipcode VARCHAR(20),
    country VARCHAR(50)
);


-- Tabel: users
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    user_name VARCHAR(50) NOT NULL,
    emailadres VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    admin BOOLEAN DEFAULT FALSE,
    user_detail_id INT,
    actief BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (user_detail_id) REFERENCES user_detail(user_detail_id)
);


-- Tabel: backtest
CREATE TABLE backtest (
    backtest_id INT AUTO_INCREMENT PRIMARY KEY,
    win_rate_percent FLOAT,
    profit_factor FLOAT,
    gross_profit FLOAT,
    gross_loss FLOAT,
    average_profit FLOAT,
    average_loss FLOAT,
    best_trade FLOAT,
    worst_trade FLOAT,
    start_date DATE,
    end_date DATE,
    duration VARCHAR(50),
    equity_final_dollar FLOAT,
    return_percent FLOAT,
    buy_hold_return_percent FLOAT,
    best_trade_percent FLOAT,
    worst_trade_percent FLOAT,
    avg_trade_percent FLOAT,
    max_trade_duration VARCHAR(50),
    avg_trade_duration VARCHAR(50),
    exposure_time_percent FLOAT,
    equity_peak_dollar FLOAT,
    commissions_dollar FLOAT,
    max_drawdown_percent FLOAT,
    avg_drawdown_percent FLOAT,
    return_ann_percent FLOAT,
    volatility_ann_percent FLOAT,
    CAGR_percent FLOAT,
    sharpe_ratio FLOAT,
    sortino_ratio FLOAT,
    calmar_ratio FLOAT,
    alpha_percent FLOAT,
    beta FLOAT,
    expectancy_percent FLOAT,
    SQN FLOAT,
    kelly_criterion FLOAT,
    user_id INT,
    name_strategy VARCHAR(30),
    commision FLOAT,
    symbol VARCHAR(20),
    html VARCHAR(100),
    date_time VARCHAR(20),
    favorite BOOLEAN DEFAULT FALSE,
    number_of_trades INT,
    timeframe VARCHAR(30),
    equity_start INT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Tabel: predictions
CREATE TABLE predictions (
    predictions_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    account_name VARCHAR(30),
    post_date VARCHAR(30),
    page INT,
    start_price FLOAT,
    start_date DATETIME,
    take_profit FLOAT,
    stop_loss FLOAT,
    symbol VARCHAR(20),
    symbol_metatrader VARCHAR(20),
    timeframe VARCHAR(20),
    indicator VARCHAR(30),
    deviation FLOAT,
    profit FLOAT,
    loss FLOAT,
    path_name VARCHAR(40),
    post_url VARCHAR(400),
    comments TEXT,
    user_id INT,
    favorite BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Tabel: suggestion
CREATE TABLE suggestion (
    suggestion_id INT AUTO_INCREMENT PRIMARY KEY,
    name_strategy_suggestion VARCHAR(30),
    symbol_suugestion VARCHAR(20),
    timeframe VARCHAR(20),
    year VARCHAR(20),
    done BOOLEAN DEFAULT FALSE,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);





-- Dummy data
INSERT INTO user_detail (first_name, last_name, street_name, house_number, city, zipcode, country) VALUES
('Alice', 'Smith', 'Maple Street', '12A', 'Springfield', '12345', 'USA'),
('Bob', 'Johnson', 'Oak Avenue', '34B', 'Shelbyville', '67890', 'USA'),
('Charlie', 'Brown', 'Pine Road', '56C', 'Ogdenville', '11223', 'USA'),
('Da', 'Kfya', 'Elm Street', '78D', 'North Haverbrook', '44556', 'Turkey'),
('Eve', 'Davis', 'Cedar Blvd', '90E', 'Capital City', '77889', 'USA');

--
INSERT INTO users (user_name, emailadres, password, admin, user_detail_id, actief) VALUES
('Alice', 'alice@example.com', 'b2c3996f564f4a49e5ab57ed85aa46c511f16df28f70c69d1604edff3e9678cc', 0, 1, 1),
('Bob', 'bob@example.com', '6479aa985b867c0bef63cea6603879237d5f7fe83f206abcfcdd6adc1cc20f7c', 0, 2, 1),
('Charlie', 'charlie@example.com', '961b6dd3ede3cb8ecbaacbd68de040cd78eb2ed5889130cceb4c49268ea4d506', 0, 3, 1),
('sa', 'Serdar61', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 0, 4, 1),
('ds', 'Dario01', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 1, 5, 1);


--
INSERT INTO suggestion (name_strategy_suggestion, symbol_suugestion, timeframe, year, done, user_id) VALUES
('Eerste1', 'NKE', '5M', '2020', 0, 4),
('Macd_cross', 'USDJPY', '15M', '2021', 0, 4),
('strat4', 'NKE', '15M', '2022', 0, 4),
('Macd_cross', 'USDJPY', '5M', '2023', 0, 4),
('Eerste1', 'NKE', '5M', '2024', 0, 4);


--
INSERT INTO predictions (
  title, account_name, post_date, page, start_price, start_date, take_profit, stop_loss,
  symbol, symbol_metatrader, timeframe, indicator, deviation, profit, loss,
  path_name, post_url, comments, user_id, favorite
) VALUES
(
  'Breakout on EURUSD', 'BjornFX', '2025-05-31', 1, 1.0820, '2025-05-31 08:00:00', 1.0900, 1.0780,
  'EURUSD', 'EURUSD', '1H', 'Bollinger Bands', 0.5, 80.0, 40.0,
  'Xanrox_post_150', 'https://example.com/post/eurusd-breakout', 'Expecting bullish continuation.', 4, 0
),
(
  'Reversal signal on USDJPY', 'JessicaFX', '2025-05-30', 2, 157.35, '2025-05-30 14:00:00', 156.80, 157.90,
  'USDJPY', 'USDJPY', '4H', 'RSI Divergence', 0.3, 55.0, 60.0,
  'Xanrox_post_151', 'https://example.com/post/usdjpy-reversal', 'Bearish divergence formed on RSI.', 4, 1
),
(
  'MACD Crossover on NKE', 'DarioEquities', '2025-05-28', 1, 105.00, '2025-05-28 10:30:00', 110.00, 102.00,
  'NKE', 'NKE', '1D', 'MACD', 0.4, 500.0, 300.0,
  'Xanrox_post_152', 'https://example.com/post/nke-macd', 'Golden cross detected on daily chart.', 4, 0
),
(
  'Support bounce on GBPUSD', 'MelissaFX', '2025-05-29', 3, 1.2600, '2025-05-29 16:00:00', 1.2680, 1.2560,
  'GBPUSD', 'GBPUSD', '1H', 'Stochastic', 0.2, 80.0, 40.0,
  'Xanrox_post_153', 'https://example.com/post/gbpusd-bounce', 'Price bouncing off key support zone.', 4, 1
);


--
INSERT INTO backtest (
  win_rate_percent, profit_factor, gross_profit, gross_loss, average_profit, average_loss, best_trade,
  worst_trade, start_date, end_date, duration, equity_final_dollar, return_percent, buy_hold_return_percent,
  best_trade_percent, worst_trade_percent, avg_trade_percent, max_trade_duration, avg_trade_duration,
  exposure_time_percent, equity_peak_dollar, commissions_dollar, max_drawdown_percent, avg_drawdown_percent,
  return_ann_percent, volatility_ann_percent, CAGR_percent, sharpe_ratio, sortino_ratio, calmar_ratio,
  alpha_percent, beta, expectancy_percent, SQN, kelly_criterion, user_id, name_strategy, commision,
  symbol, html, date_time, favorite, number_of_trades, timeframe, equity_start
) VALUES
(
  32.213, 0.79, 14751.3, 18789.1, 90.499, -55.1, 402.93,
  -1659.43, '2024-01-02', '2024-12-31', '364 days 06:15:00', 5962.2, -40.378, -29.634,
  4.828, -17.392, -0.103, '4 days 05:15:00', '0 days 17:14:00', 99.404, 11371.3, 0, -49.157, -2.438,
  -40.378, 20.397, 0, -1.98, -1.389, -0.821,
  0, 0, -0.092, -1.412, -0.091, 4, 'Eerste1', 0,
  'EURUSD', 'Eerste1_EURUSD_2021_1H_59', '2021', 0, 506, '1H', 10000
),
(
  37.838, 1.933, 8189.13, 4500.26, 584.938, -195.663, 2114,
  -646.08, '2024-01-02', '2024-12-31', '364 days 04:00:00', 13688.9, 36.889, -29.653,
  22.394, -6.623, 0.857, '26 days 20:00:00', '9 days 00:00:00', 91.071, 15227.6, 0, -11.576, -3.168,
  36.889, 43.31, 0, 0.852, 2.216, 3.187,
  0, 0, 0.969, 1.152, 0.17, 4, 'Macd_cross', 0,
  'NKE', 'Macd_cross_NKE_2024_15M_72', '2024', 0, 37, '15M', 10000
);

