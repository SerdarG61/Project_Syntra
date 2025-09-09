import mysql.connector
from mysql.connector import Error
import hashlib


class Database:
    def __init__(self, userid = None):
        self.connection = None
        self.database_name = 'monitron'
        self.connect()
        self.userid = userid
        self.set_info()


    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='root',
                database= self.database_name,
                auth_plugin='mysql_native_password'
            )
            print("✅ Verbonden met Moneytron database")
            self.cursor = self.connection.cursor()
        except Error as e:
            print(f"❌ Databasefout: {e}")
            raise

    def get_connection(self):
        return self.connection

    def execute_query(self,sql_string):
        self.cursor.execute(sql_string)
        self.connection.commit()

    def get_dict_data(self, sql_string, keys=None):
        self.cursor.execute(sql_string)
        data = self.cursor.fetchall()

        # Als er geen keys zijn meegegeven dan worden de kolomnamen de keys
        if keys is None:
            keys = [desc[0] for desc in self.cursor.description]

        return [dict(zip(keys, row)) for row in data]

    def get_list_data(self, sql_string):
        self.cursor.execute(sql_string)
        data = self.cursor.fetchall()

        if not data:
            return []

        # Als er maar 1 kolom is: 1D-list
        if len(data[0]) == 1:
            return [row[0] for row in data]
        else:
            # Geeft 2D-list terug
            return [list(row) for row in data]


    # USED TO CHECK NEXT AUTO INCREMENT ID OF TABLE
    def set_info(self):
        query = f"SET information_schema_stats_expiry = 0"
        self.execute_query(query)


    #GET AVAILBLE STRATEGIES THAT USER CAN USE
    def get_strategies(self):
        query = f"SELECT DISTINCT name_strategy_suggestion FROM suggestion WHERE user_id = {self.userid}"
        data = self.get_list_data(query)
        return data


    # AUTOBACKTEST
    def get_suggestions(self):
        query = f"SELECT suggestion_id, name_strategy_suggestion, symbol_suugestion, timeframe, year FROM suggestion WHERE done = 0 AND user_id = {self.userid} "
        keys = ['id', 'strategie', 'symbool', 'timeframe', 'datum']
        data = self.get_dict_data(query, keys)
        return data

    def check_suggestion(self, strategy_name, symbol, timeframe, year):
        query = f"""SELECT suggestion_id, done FROM suggestion 
        WHERE name_strategy_suggestion = '{strategy_name}' AND symbol_suugestion = '{symbol}' AND timeframe = '{timeframe}' AND year = '{year}' AND user_id = {self.userid} """

        data = self.get_dict_data(query)
        return data

    def add_suggestion(self,strategy_name, symbol, timeframe, year, done):
        query = f"""
        INSERT INTO suggestion (name_strategy_suggestion, symbol_suugestion, timeframe, year, done, user_id
        ) VALUES ('{strategy_name}', '{symbol}', '{timeframe}', '{year}', {done}, {self.userid} )
        """
        self.execute_query(query)

    def complete_suggestion(self,suggestion_id):
        query = f"UPDATE suggestion SET done = 1 WHERE suggestion_id = {suggestion_id}"
        self.execute_query(query)

    def get_next_suggestionid(self):
        query = f"""SELECT AUTO_INCREMENT
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = '{self.database_name}'
        AND TABLE_NAME = 'suggestion' """
        data = self.get_list_data(query)
        return data


    # MANUAL AND AUTOMATIC BACKTEST
    def add_backtest(self, output, strategy_name, symbol, timeframe, year, html, commission, equity_start):
        def to_float(value):
            try:
                return float(value)
            except (ValueError, TypeError):
                return None

        def to_int(value):
            try:
                return int(float(value))
            except (ValueError, TypeError):
                return None

        # Required fallback for missing optional keys
        alpha = to_float(output.get("Alpha [%]", 0.0))
        beta = to_float(output.get("Beta", 0.0))
        cagr = to_float(output.get("CAGR [%]", 0.0))

        query = f"""
        INSERT INTO backtest (
            win_rate_percent, profit_factor, gross_profit, gross_loss, average_profit, average_loss,
            best_trade, worst_trade, start_date, end_date, duration, equity_final_dollar,
            return_percent, buy_hold_return_percent, best_trade_percent, worst_trade_percent,
            avg_trade_percent, max_trade_duration, avg_trade_duration, exposure_time_percent,
            equity_peak_dollar, commissions_dollar, max_drawdown_percent, avg_drawdown_percent,
            return_ann_percent, volatility_ann_percent, CAGR_percent, sharpe_ratio, sortino_ratio,
            calmar_ratio, alpha_percent, beta, expectancy_percent, SQN, kelly_criterion,
            user_id, name_strategy, commision, symbol, html, date_time, favorite, number_of_trades, timeframe, equity_start
        ) VALUES (
            {to_float(output["Win Rate [%]"])}, {to_float(output["Profit Factor"])}, {to_float(output["Gross Profit"])}, {to_float(output["Gross Loss"])},
            {to_float(output["Average Profit"])}, {to_float(output["Average Loss"])}, {to_float(output["Best Trade"])}, {to_float(output["Worst Trade"])},
            '{output["Start"][:10]}', '{output["End"][:10]}', '{output["Duration"]}', {to_float(output["Equity Final [$]"])},
            {to_float(output["Return [%]"])}, {to_float(output["Buy & Hold Return [%]"])}, {to_float(output["Best Trade [%]"])}, {to_float(output["Worst Trade [%]"])},
            {to_float(output["Avg. Trade [%]"])}, '{output["Max. Trade Duration"]}', '{output["Avg. Trade Duration"]}', {to_float(output["Exposure Time [%]"])},
            {to_float(output["Equity Peak [$]"])}, {to_float(output["Commissions [$]"])}, {to_float(output["Max. Drawdown [%]"])}, {to_float(output["Avg. Drawdown [%]"])},
            {to_float(output["Return (Ann.) [%]"])}, {to_float(output["Volatility (Ann.) [%]"])}, {cagr}, {to_float(output["Sharpe Ratio"])},
            {to_float(output["Sortino Ratio"])}, {to_float(output["Calmar Ratio"])}, {alpha}, {beta},
            {to_float(output["Expectancy [%]"])}, {to_float(output["SQN"])}, {to_float(output["Kelly Criterion"])},
            {self.userid}, '{strategy_name}', {commission}, '{symbol}', '{html}', '{year}', 0, {to_int(output["# Trades"])}, '{timeframe}', {equity_start}
        );
        """
        self.execute_query(query)


    # STRATEGY OVERVIEW
    def get_backtests(self):
        query = f""" SELECT backtest_id, name_strategy, symbol, date_time, timeframe, number_of_trades, win_rate_percent, profit_factor, gross_profit, 
        gross_loss, commissions_dollar, equity_start, equity_final_dollar, return_percent, buy_hold_return_percent,
        commision, html, favorite
        FROM backtest WHERE user_id = {self.userid}
        """
        data = self.get_list_data(query)
        return data

    def add_favorite_backtest(self, backtest_id):
        query = f"UPDATE backtest SET favorite = 1 WHERE backtest_id = {backtest_id} AND user_id = {self.userid}"
        self.execute_query(query)

    def remove_favorite_backtest(self, backtest_id):
        query = f"UPDATE backtest SET favorite = 0 WHERE backtest_id = {backtest_id} AND user_id = {self.userid}"
        self.execute_query(query)

    def delete_backtest(self, backtest_id):
        query = f"DELETE FROM backtest WHERE backtest_id = {backtest_id} "
        self.execute_query(query)

    def get_next_backtestid(self): #strategy, symbol, year, timeframe):
        query = f"""SELECT AUTO_INCREMENT
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = '{self.database_name}'
        AND TABLE_NAME = 'backtest' """
        data = self.get_list_data(query)
        return data


    #VIEW PREDICTIONSLIST
    def get_predictions(self):
        query = f"""
            SELECT 
                predictions_id, title, account_name, post_date, page, start_price, take_profit, stop_loss, 
                profit, loss, symbol, timeframe, indicator, post_url,
                favorite, path_name
            FROM predictions 
            WHERE user_id = {self.userid}
        """
        data = self.get_list_data(query)
        return data

    def add_prediction(self,post_url, username, symbol, timeframe, post_date, title, page, path_name):
        query = f"""
                INSERT INTO predictions (post_url, account_name, symbol, timeframe, post_date, title, page, path_name, user_id)
                VALUES ('{post_url}', '{username}', '{symbol}', '{timeframe}', '{post_date}', '{title}', {page}, '{path_name}', {self.userid})
            """
        self.execute_query(query)

    def add_favorite_prediction(self, predictions_id):
        query = f"UPDATE predictions SET favorite = 1 WHERE predictions_id = {predictions_id} AND user_id = {self.userid}"
        self.execute_query(query)

    def remove_favorite_prediction(self, predictions_id):
        query = f"UPDATE predictions SET favorite = 0 WHERE predictions_id = {predictions_id} AND user_id = {self.userid}"
        self.execute_query(query)

    def delete_prediction(self, predictions_id):
        query = f"DELETE FROM predictions WHERE predictions_id = {predictions_id}"
        self.execute_query(query)

    def get_next_predictionid(self): #strategy, symbol, year, timeframe):
        query = f"""SELECT AUTO_INCREMENT
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = '{self.database_name}'
        AND TABLE_NAME = 'predictions' """
        data = self.get_list_data(query)
        return data


    #ADMIN PANEL
    def get_users(self):
        query = """
            SELECT u.user_id, u.user_name, u.emailadres, u.admin,
                   ud.first_name, ud.last_name, ud.country, ud.city, ud.zipcode, 
                   ud.street_name, ud.house_number 
            FROM users u
            JOIN user_detail ud ON u.user_detail_id = ud.user_detail_id
            WHERE u.actief = 1
        """
        data = self.get_list_data(query)
        return data

    def delete_user(self, user_id):
        query = f" UPDATE users SET actief = 0 WHERE user_id = {user_id}"
        self.execute_query(query)


    # LOGIN
    def check_user(self, email, password):
        password = hashlib.sha256(password.encode()).hexdigest()
        query = f"""
            SELECT u.user_name, u.user_id, u.admin
            FROM users u
            WHERE u.emailadres = '{email}' AND u.password = '{password}' AND u.actief = 1
        """
        data = self.get_dict_data(query)
        return data


    # REGISTER
    def register(self, user_data):
        self.cursor.execute("""
            INSERT INTO user_detail 
            (first_name, last_name, street_name, house_number, city, zipcode, country)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            user_data.get('first_name'),
            user_data.get('last_name'),
            user_data['street_name'],
            user_data['house_number'],
            user_data['city'],
            user_data['zipcode'],
            user_data['country']
        ))
        self.connection.commit()

        detail_id = self.cursor.lastrowid
        print(detail_id)
        encrypted_password = hashlib.sha256(user_data['password'].encode()).hexdigest()

        query2 = f"""
                INSERT INTO users 
                (user_name, emailadres, password, admin, user_detail_id, actief)
                VALUES ('{user_data['username']}', '{user_data['email']}', '{encrypted_password}', "0", {detail_id}, "1")
                """

        self.execute_query(query2)
        return detail_id









