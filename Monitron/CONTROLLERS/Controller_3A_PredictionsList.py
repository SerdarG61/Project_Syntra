from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import traceback
import time
import os
import re



class PredictionsListController:
    def __init__(self, modeldata, modeldatabase, view3a):
        self.modeldata = modeldata
        self.modeldatabase = modeldatabase
        self.view3a = view3a

        # Connect to the add button that opens the dialog
        self.view3a.voeg_toe_btn.clicked.connect(self.handle_open_dialog)

        # Connect to the signals that the table in view 3A sends
        self.view3a.prediction_table.delete_row_signal.connect(self.handle_delete_prediction)
        self.view3a.prediction_table.add_favorite_signal.connect(self.handle_add_favorite)
        self.view3a.prediction_table.remove_favorite_signal.connect(self.handle_remove_favorite)


    def handle_open_dialog(self):
        # Connect to the dialog that is opened when adding account
        dialog, add_btn, input_field = self.view3a.open_account_dialog()
        add_btn.clicked.connect(lambda: self.handle_add_account(input_field, dialog))
        dialog.exec()

    def handle_add_account(self, input_field, dialog):
        account_name = input_field.text()
        print("Account name:", account_name)
        dialog.accept()

        # Get predictions
        self.get_predictions_tradingview(account_name)

    def handle_delete_prediction(self, predictionid):
        print(f"Prediction {predictionid} is deleted! ")
        self.modeldatabase.delete_prediction(predictionid)

    def handle_add_favorite(self, predictionid):
        print(f"Prediction {predictionid} is added to favorites!")
        self.modeldatabase.add_favorite_prediction(predictionid)

    def handle_remove_favorite(self, predictionid):
        print(f"Prediction {predictionid} is removed from favorites!")
        self.modeldatabase.remove_favorite_prediction(predictionid)




    # Extract data from Tradingview
    def extract_chart_name_and_timeframe(self,canvas_html):
        match = re.search(r'Chart for ([^,]+),\s*([^"]+)', canvas_html)
        if match:
            return match.group(1).strip(), match.group(2).strip()
        return "Onbekend", "Onbekend"


    # Gets date the prediction was posted
    def extract_datetime_from_shadow_dom(self,driver):
        return driver.execute_script("""
            const publication = document.querySelector('.js-publication-view');
            if (!publication) return null;

            const normalTime = publication.querySelector('.time-tazsg7p7 time');
            if (normalTime) return normalTime.getAttribute('datetime');

            const relativeTime = publication.querySelector('relative-time');
            if (relativeTime) {
                const eventTime = relativeTime.getAttribute('event-time');
                if (eventTime) return eventTime;
                return relativeTime.textContent;
            }

            return null;
        """)


    def extract_chart_title(self,driver):
        return driver.execute_script("""
            const publication = document.querySelector('.js-publication-view');
            if (!publication) return null;

            const titleEl = publication.querySelector('h1, .tv-chart-view__title');
            if (titleEl) return titleEl.textContent.trim();

            return null;
        """)



    # Get all predictions from an account on Tradingview
    def get_predictions_tradingview(self, username):
        username = username
        output_folder = self.modeldata.user_folder_path

        # The next prediction id that will be in the database
        prediction_id = self.modeldatabase.get_next_predictionid()


        # Setup
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        wait = WebDriverWait(driver, 30)


        try:
            # Verzamel alle unieke post URLs door paginatie te volgen
            page = 1
            all_post_urls = set()
            url_to_page_map = {}  # Houd bij op welke pagina URL is gevonden

            while True:
                page_url = f"https://www.tradingview.com/u/{username}/page-{page}/"
                print(f"🔄 Laden pagina {page}: {page_url}")
                driver.get(page_url)

                try:
                    # Waits max 30 seconds until presence of element is located
                    wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/chart/')]")))

                except TimeoutException:
                    print(f"❌ Timeout wachten op posts op pagina {page}, stoppen.")
                    break

                post_elements = driver.find_elements(By.XPATH, "//a[contains(@href, '/chart/')]")
                page_post_urls = {elem.get_attribute("href") for elem in post_elements}

                print(f"Posts gevonden op pagina {page}:")
                for url in page_post_urls:
                    print("  -", url)

                if not page_post_urls:
                    print("❌ Geen posts gevonden op deze pagina, stoppen met laden.")
                    break

                nieuwe_urls = page_post_urls - all_post_urls
                if not nieuwe_urls:
                    print("🔚 Geen nieuwe posts meer, stoppen.")
                    break

                for url in nieuwe_urls:
                    url_to_page_map[url] = page

                all_post_urls.update(nieuwe_urls)
                print(f"✅ Pagina {page}: {len(nieuwe_urls)} nieuwe posts gevonden, totaal: {len(all_post_urls)}")
                page += 1


            # Duplicaten verwijderen op basis van genormaliseerde URL
            unique_post_map = {}
            duplicates = 0

            for url in all_post_urls:
                base_url = url.split("?")[0].split("#")[0].rstrip("/")
                if base_url == "https://www.tradingview.com/chart":
                    duplicates += 1
                elif base_url in unique_post_map:
                    duplicates += 1
                else:
                    unique_post_map[base_url] = url


            post_urls = list(unique_post_map.values())
            print(f"🎯 Totaal {len(post_urls)} unieke chart-links gevonden.\n")


            # Loop over elke post URL en verwerk ze
            for i, post_url in enumerate(post_urls, start=1):
                try:
                    found_page = url_to_page_map.get(post_url, "Onbekend")
                    print(f"➡️ Bezoek post {i}/{len(post_urls)}: {post_url} (gevonden op pagina {found_page})")
                    driver.get(post_url)
                    time.sleep(3)

                    canvas = wait.until(
                        EC.presence_of_element_located((By.XPATH, "//canvas[@data-name='pane-top-canvas']")))
                    canvas_html = driver.execute_script("return arguments[0].outerHTML;", canvas)

                    try:
                        chart_area = wait.until(EC.presence_of_element_located(
                            (By.XPATH, "//div[contains(@class, 'chart-container')]")
                        ))
                    except TimeoutException:
                        chart_area = canvas.find_element(By.XPATH,
                                                         "./ancestor::div[contains(@class, 'chart-container')]")

                    driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
                                          chart_area)
                    time.sleep(1)

                    screenshot_file = f"{username}_post_{prediction_id[0]}.png"
                    screenshot_path = os.path.join(output_folder, screenshot_file)
                    chart_area.screenshot(screenshot_path)

                    trading_pair, timeframe = self.extract_chart_name_and_timeframe(canvas_html)

                    # 📅 Datum en titel ophalen via shadow DOM
                    try:
                        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "js-publication-view")))
                        post_datetime = self.extract_datetime_from_shadow_dom(driver) or "Niet gevonden"
                        chart_title = self.extract_chart_title(driver) or "Geen titel gevonden"
                    except TimeoutException:
                        post_datetime = "Niet gevonden"
                        chart_title = "Geen titel gevonden"

                    print(f"\n📊 POST {i}")
                    print(f"🔗 URL:                   {post_url}")
                    print(f"👤 Account Name:          {username}")
                    print(f"📈 Broker/Tradingpair:    {trading_pair}")
                    print(f"🕒 Timeframe:             {timeframe}")
                    print(f"📅 Date & time:           {post_datetime}")
                    print(f"📝 Chart Title:           {chart_title}")
                    print(f"📄 Gevonden op pagina:     {found_page}")
                    print(f"🖼️ Screenshot:            {screenshot_file}")
                    print("-" * 60)

                    self.modeldatabase.add_prediction(post_url, username, trading_pair, timeframe, post_datetime, chart_title, found_page, screenshot_file)

                    prediction_id[0] += 1


                except Exception as post_error:
                    print(f"\n⚠️ Fout bij post {i} – {post_url}")
                    traceback.print_exc()
                    continue


        except Exception as e:
            print("\n❌ Fout tijdens scraping:")
            traceback.print_exc()

        finally:
            driver.quit()




