from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
import time

import psycopg2
from psycopg2 import sql

DB_CONFIG = {
    "host": "localhost",
    "database": "Auto_database",
    "user": "postgres",
    "password": "Vip$101101",
    "port": "5432"
}

conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()

# Настройка Selenium
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
options.add_argument("--headless")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

def safe_click(driver, element):
    """Попытка кликнуть по элементу с прокруткой и JS fallback."""
    try:
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)
        element.click()
    except Exception as e1:
        print("Обычный клик не сработал:")
        try:
            driver.execute_script("arguments[0].click();", element)
            print("Клик с помощью JS выполнен успешно")
        except Exception as e2:
            print("Ошибка JS-клика:", e2)
            raise e2
try:
    price_on_page = 70000
    while price_on_page < 100000000:
        price_high = price_on_page + 499999

        try:
            url = f'https://auto.ru/rossiya/cars/all/?price_from={price_on_page}&price_to={price_high}'
            driver.get(url)

            # Подождать до 20 секунд, пока не появится хотя бы один блок объявления
            wait = WebDriverWait(driver, 3)
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".ListingItem")))

            pages_list = driver.find_elements(By.CSS_SELECTOR, "a.ListingPagination__page")
            last_page = pages_list[-1].text
            last_page=int(last_page)

            flag_first_page = 0
            
            for i in range(1, last_page + 1):

                if flag_first_page == 0:

                    flag_first_page += 1
                # Получаем все объявления
                    ads = driver.find_elements(By.CSS_SELECTOR, ".ListingItem")
                    print(f"Найдено объявлений: {len(ads)}")

                    # Печатаем первые несколько объявлений
                    for ad in ads:
                        print("Страница:", i)
                        link = ad.find_element(By.CSS_SELECTOR, 'a.ListingItemTitle__link').get_attribute("href")
                        print(link)
                        driver.execute_script("window.open('');")
                        driver.switch_to.window(driver.window_handles[1])
                        driver.get(link)

                        try:
                            WebDriverWait(driver, 4).until(
                                EC.presence_of_element_located((By.CSS_SELECTOR, "h1.CardHead__title")))
                            
                            try:
                                name = driver.find_element(By.CSS_SELECTOR, "h1.CardHead__title")
                                name = name.text.split(",")[0]
                            except Exception as e:
                                name = None
                                print(e)
                            
                            print(name)

                            try:
                                year_of_release = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_year")
                                year_of_release = year_of_release.text.split("Год выпуска")[1][1:]
                            except Exception as e:
                                year_of_release = None
                                print(e)

                            print(year_of_release)

                            try:
                                miliage = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_kmAge")
                                miliage = miliage.text.split("Пробег")[1][1:]
                                miliage = miliage[:-2]
                            except Exception as e:
                                miliage = None
                                print(e)
                                
                            print(miliage)

                            try:
                                color = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_color")
                                color = color.text.split("Цвет")[1][1:]
                            except Exception as e:
                                color = None
                                print(e)
                            
                            print(color)

                            try:
                                car_body = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_bodytype")
                                car_body = car_body.text.split("Кузов")[1][1:]
                            except Exception as e:
                                car_body = None
                                print(e)
                            
                            print(car_body)

                            try:
                                tax = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_transportTax")
                                tax = tax.text.split("Налог")[1][1:]
                                tax = tax[:-8]
                            except Exception as e:
                                tax = None
                                print(e)
                                
                            print(tax)

                            try:
                                rudder = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_wheel")
                                rudder = rudder.text.split("Руль")[1][1:]
                            except Exception as e:
                                rudder = None
                                print(e)
                            
                            print(rudder)

                            try:
                                drive = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_drive")
                                drive = drive.text.split("Привод")[1][1:]
                            except Exception as e:
                                drive = None
                                print(e)
                            
                            print(drive)

                            try:
                                transmission = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_transmission")
                                transmission = transmission.text.split("Коробка")[1][1:]
                            except Exception as e:
                                transmission = None
                                print(e)

                            print(transmission)

                            try:
                                condition = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_state")
                                condition = condition.text.split("Состояние")[1][1:]
                            except Exception as e:
                                condition = None
                                print(e)

                            print(condition)

                            try:
                                owners = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_ownersCount")
                                owners = owners.text.split("Владельцы")[1][1:]
                            except Exception as e:
                                owners = None
                                print(e)

                            print(owners)

                            try:
                                engine_capacity_litr = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_engine")
                                engine_capacity_litr = engine_capacity_litr.text.split("Двигатель")[1]
                                engine_capacity_litr = engine_capacity_litr.split("/")
                                print(engine_capacity_litr)
                                if engine_capacity_litr[0][-2] == "л":
                                    engine_capacity_litr = engine_capacity_litr[0][:-3]
                                    engine_capacity_litr = engine_capacity_litr[1:]
                                else:
                                    engine_capacity_litr = None
                            except Exception as e:
                                print(e)
                                engine_capacity_litr = None

                            print(engine_capacity_litr)

                            try:
                                price = driver.find_element(By.CSS_SELECTOR, ".PriceUsedOfferNew__price-VRrW8")
                                price = price.text[:-2]
                            except Exception as e:
                                print("Не получилось узнать цену", e)
                                price = None

                            print(price)


                            button = driver.find_element(By.CSS_SELECTOR, "button.CardInfo__buttonSpecifications-qSEUu")
                            safe_click(driver, button)
                            print("сработало зашибись")


                            parent_blocks = driver.find_elements(By.CSS_SELECTOR, ".ModificationInfo__group-RYeJn")
                            print(len(parent_blocks))

                            brand_country = None
                            class_auto = None
                            number_of_doors = None
                            number_of_seats = None
                            length = None
                            width = None
                            high = None
                            clearence = None
                            trunk_volume = None
                            curb_weight = None
                            type_of_front_suspension = None
                            type_rear_suspension = None
                            front_brakes = None
                            rear_brakes = None
                            max_speed = None
                            acceleration = None
                            expenditure = None
                            type_engine = None
                            engine_capacit_sm = None
                            type_of_boost = None
                            max_power = None





                            for parent_block in parent_blocks:
                                time.sleep(0.05)
                                element = parent_block.find_element(By.CSS_SELECTOR, "h3.ModificationInfo__groupName-Egj4Q")
                                
                                if element.text == "Общая информация":
                                    main_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_main in main_info:
                                        element_object = element_main.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Страна марки ":
                                            brand_country = element_object[1][:-1]
                                            print(brand_country)

                                        if element_object[0] == "Класс автомобиля ":
                                            class_auto = element_object[1][:-1]
                                            print(class_auto)

                                        if element_object[0] == "Количество дверей ":
                                            number_of_doors = element_object[1][:-1]
                                            print(number_of_doors)

                                        if element_object[0] == "Количество мест ":
                                            number_of_seats = element_object[1][:-1]
                                            print(number_of_seats) 

                                if element.text == "Размеры":
                                    size_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_size in size_info:
                                        element_object = element_size.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Длина ":
                                            length = element_object[1][:-3]
                                            print(length)

                                        if element_object[0] == "Ширина ":
                                            width  = element_object[1][:-3]
                                            print(width)

                                        if element_object[0] == "Высота ":
                                            high = element_object[1][:-3]
                                            print(high)

                                        if element_object[0] == "Клиренс ":
                                            clearence = element_object[1][:-3]
                                            print(clearence)

                                if element.text == "Объём и масса":
                                    volume_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_volume in volume_info:
                                        element_object = element_volume.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Объем багажника мин/макс ":
                                            trunk_volume = element_object[1][:-2]
                                            print(trunk_volume)

                                        if element_object[0] == "Снаряженная масса ":
                                            curb_weight = element_object[1][:-3]
                                            print(curb_weight)

                                if element.text == "Подвеска и тормоза":
                                    suspension_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_suspension in suspension_info:
                                        element_object = element_suspension.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Тип передней подвески ":
                                            type_of_front_suspension = element_object[1][:-1]
                                            print(type_of_front_suspension)

                                        if element_object[0] == "Тип задней подвески ":
                                            type_rear_suspension = element_object[1][:-1]
                                            print(type_rear_suspension)

                                        if element_object[0] == "Передние тормоза ":
                                            front_brakes = element_object[1][:-1]
                                            print(front_brakes)
                                        
                                        if element_object[0] == "Задние тормоза ":
                                            rear_brakes = element_object[1][:-1]
                                            print(rear_brakes)

                                if element.text == "Эксплуатационные показатели":
                                    exp_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_exp in exp_info:
                                        element_object = element_exp.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Максимальная скорость ":
                                            max_speed = element_object[1][:-5]
                                            print(max_speed)
                                        
                                        if element_object[0] == "Разгон до 100 км/ч ":
                                            acceleration = element_object[1][:-2]
                                            print(acceleration)

                                        if element_object[0] == "Расход топлива, город/трасса/смешанный ":
                                            expenditure = element_object[1][:-9]
                                            expenditure = expenditure.split("/")
                                            expenditure = expenditure[0]
                                            try:
                                                if '.' in expenditure:
                                                    expenditure = float(expenditure)
                                                else:
                                                    expenditure = int(expenditure)
                                            except Exception as e:
                                                print(e)
                                                expenditure = None
                                            print(expenditure)

                                if element.text == "Двигатель":
                                    engine_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_engine in engine_info:
                                        element_object = element_engine.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Тип двигателя ":
                                            type_engine = element_object[1][:-1]
                                            print(type_engine)

                                        if element_object[0] == "Объем двигателя ":
                                            engine_capacit_sm = element_object[1][:-4]
                                            print(engine_capacit_sm)

                                        if element_object[0] == "Тип наддува ":
                                            type_of_boost = element_object[1][:-1]
                                            print(type_of_boost)

                                        if element_object[0] == "Максимальная мощность ":
                                            max_power = element_object[1].split("л.с.")
                                            max_power = max_power[0][:-1]
                                            print(max_power)

                                        if element_object[0] == "Максимальный крутящий момент ":
                                            max_torque = element_object[1].split("Н⋅м")
                                            max_torque = max_torque[0][:-1]
                                            print(max_torque)

                                        



                                    
                            # Здесь можно парсить данные со страницы объявления
                            # Здесь можно парсить данные со страницы объявления

                            print("Страница объявления загружена")
                            query = sql.SQL("""INSERT INTO main (link, name, color, car_body, tax, year_of_release, mileage, rudder, drive, transmission, condition, owners, brand_country, class, number_of_doors, number_of_seats, length, width, high, clearence, trunk_volume, curb_weight, type_of_front_suspension, type_rear_suspension, front_brakes, rear_brakes, max_speed, acceleration, expenditure, type_engine, engine_capacit_sm, engine_capacity_litr, type_of_boost, max_power, max_torque, price) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""")
                            cur.execute(query, (link, name, color, car_body, tax, year_of_release, miliage, rudder, drive, transmission, condition, owners, brand_country, class_auto, number_of_doors, number_of_seats, length, width, high, clearence, trunk_volume, curb_weight, type_of_front_suspension, type_rear_suspension, front_brakes, rear_brakes, max_speed, acceleration, expenditure, type_engine, engine_capacit_sm, engine_capacity_litr, type_of_boost, max_power, max_torque, price))
                            conn.commit()
                                    
                        except Exception as e:
                            print("Не удалось загрузить страницу объявления:", e)

                                
                        # Закрываем вкладку и возвращаемся
                        driver.close()
                        driver.switch_to.window(driver.window_handles[0])
                                
                        # Пауза между запросами
                        time.sleep(1)

                else:

                    url = f'https://auto.ru/rossiya/cars/all/?price_from={price_on_page}&price_to={price_high}&page={i}'
                    driver.get(url)

                    # Подождать до 20 секунд, пока не появится хотя бы один блок объявления
                    wait = WebDriverWait(driver, 3)
                    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".ListingItem")))

                    ads = driver.find_elements(By.CSS_SELECTOR, ".ListingItem")
                    print(f"Найдено объявлений: {len(ads)}")

                    # Печатаем первые несколько объявлений
                    for ad in ads:
                        print("Страница:", i)
                        link = ad.find_element(By.CSS_SELECTOR, 'a.ListingItemTitle__link').get_attribute("href")
                        print(link)
                        driver.execute_script("window.open('');")
                        driver.switch_to.window(driver.window_handles[1])
                        driver.get(link)

                        try:
                            WebDriverWait(driver, 4).until(
                                EC.presence_of_element_located((By.CSS_SELECTOR, "h1.CardHead__title")))
                            
                            try:
                                name = driver.find_element(By.CSS_SELECTOR, "h1.CardHead__title")
                                name = name.text.split(",")[0]
                            except Exception as e:
                                name = None
                                print(e)
                            
                            print(name)

                            try:
                                year_of_release = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_year")
                                year_of_release = year_of_release.text.split("Год выпуска")[1][1:]
                            except Exception as e:
                                year_of_release = None
                                print(e)

                            print(year_of_release)

                            try:
                                miliage = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_kmAge")
                                miliage = miliage.text.split("Пробег")[1][1:]
                                miliage = miliage[:-2]
                            except Exception as e:
                                miliage = None
                                print(e)
                                
                            print(miliage)

                            try:
                                color = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_color")
                                color = color.text.split("Цвет")[1][1:]
                            except Exception as e:
                                color = None
                                print(e)
                            
                            print(color)

                            try:
                                car_body = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_bodytype")
                                car_body = car_body.text.split("Кузов")[1][1:]
                            except Exception as e:
                                car_body = None
                                print(e)
                            
                            print(car_body)

                            try:
                                tax = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_transportTax")
                                tax = tax.text.split("Налог")[1][1:]
                                tax = tax[:-8]
                            except Exception as e:
                                tax = None
                                print(e)
                                
                            print(tax)

                            try:
                                rudder = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_wheel")
                                rudder = rudder.text.split("Руль")[1][1:]
                            except Exception as e:
                                rudder = None
                                print(e)
                            
                            print(rudder)

                            try:
                                drive = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_drive")
                                drive = drive.text.split("Привод")[1][1:]
                            except Exception as e:
                                drive = None
                                print(e)
                            
                            print(drive)

                            try:
                                transmission = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_transmission")
                                transmission = transmission.text.split("Коробка")[1][1:]
                            except Exception as e:
                                transmission = None
                                print(e)

                            print(transmission)

                            try:
                                condition = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_state")
                                condition = condition.text.split("Состояние")[1][1:]
                            except Exception as e:
                                condition = None
                                print(e)

                            print(condition)

                            try:
                                owners = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_ownersCount")
                                owners = owners.text.split("Владельцы")[1][1:]
                            except Exception as e:
                                owners = None
                                print(e)

                            print(owners)

                            try:
                                engine_capacity_litr = driver.find_element(By.CSS_SELECTOR, "li.CardInfoRow_engine")
                                engine_capacity_litr = engine_capacity_litr.text.split("Двигатель")[1]
                                engine_capacity_litr = engine_capacity_litr.split("/")
                                print(engine_capacity_litr)
                                if engine_capacity_litr[0][-2] == "л":
                                    engine_capacity_litr = engine_capacity_litr[0][:-3]
                                    engine_capacity_litr = engine_capacity_litr[1:]
                                else:
                                    engine_capacity_litr = None
                            except Exception as e:
                                print(e)
                                engine_capacity_litr = None

                            print(engine_capacity_litr)

                            try:
                                price = driver.find_element(By.CSS_SELECTOR, ".PriceUsedOfferNew__price-VRrW8")
                                price = price.text[:-2]
                            except Exception as e:
                                print("Не получилось узнать цену", e)
                                price = None

                            print(price)


                            button = driver.find_element(By.CSS_SELECTOR, "button.CardInfo__buttonSpecifications-qSEUu")
                            safe_click(driver, button)
                            print("сработало зашибись")


                            parent_blocks = driver.find_elements(By.CSS_SELECTOR, ".ModificationInfo__group-RYeJn")
                            print(len(parent_blocks))

                            brand_country = None
                            class_auto = None
                            number_of_doors = None
                            number_of_seats = None
                            length = None
                            width = None
                            high = None
                            clearence = None
                            trunk_volume = None
                            curb_weight = None
                            type_of_front_suspension = None
                            type_rear_suspension = None
                            front_brakes = None
                            rear_brakes = None
                            max_speed = None
                            acceleration = None
                            expenditure = None
                            type_engine = None
                            engine_capacit_sm = None
                            type_of_boost = None
                            max_power = None





                            for parent_block in parent_blocks:
                                time.sleep(0.05)
                                element = parent_block.find_element(By.CSS_SELECTOR, "h3.ModificationInfo__groupName-Egj4Q")
                                
                                if element.text == "Общая информация":
                                    main_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_main in main_info:
                                        element_object = element_main.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Страна марки ":
                                            brand_country = element_object[1][:-1]
                                            print(brand_country)

                                        if element_object[0] == "Класс автомобиля ":
                                            class_auto = element_object[1][:-1]
                                            print(class_auto)

                                        if element_object[0] == "Количество дверей ":
                                            number_of_doors = element_object[1][:-1]
                                            print(number_of_doors)

                                        if element_object[0] == "Количество мест ":
                                            number_of_seats = element_object[1][:-1]
                                            print(number_of_seats) 

                                if element.text == "Размеры":
                                    size_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_size in size_info:
                                        element_object = element_size.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Длина ":
                                            length = element_object[1][:-3]
                                            print(length)

                                        if element_object[0] == "Ширина ":
                                            width  = element_object[1][:-3]
                                            print(width)

                                        if element_object[0] == "Высота ":
                                            high = element_object[1][:-3]
                                            print(high)

                                        if element_object[0] == "Клиренс ":
                                            clearence = element_object[1][:-3]
                                            print(clearence)

                                if element.text == "Объём и масса":
                                    volume_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_volume in volume_info:
                                        element_object = element_volume.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Объем багажника мин/макс ":
                                            trunk_volume = element_object[1][:-2]
                                            print(trunk_volume)

                                        if element_object[0] == "Снаряженная масса ":
                                            curb_weight = element_object[1][:-3]
                                            print(curb_weight)

                                if element.text == "Подвеска и тормоза":
                                    suspension_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_suspension in suspension_info:
                                        element_object = element_suspension.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Тип передней подвески ":
                                            type_of_front_suspension = element_object[1][:-1]
                                            print(type_of_front_suspension)

                                        if element_object[0] == "Тип задней подвески ":
                                            type_rear_suspension = element_object[1][:-1]
                                            print(type_rear_suspension)

                                        if element_object[0] == "Передние тормоза ":
                                            front_brakes = element_object[1][:-1]
                                            print(front_brakes)
                                        
                                        if element_object[0] == "Задние тормоза ":
                                            rear_brakes = element_object[1][:-1]
                                            print(rear_brakes)

                                if element.text == "Эксплуатационные показатели":
                                    exp_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_exp in exp_info:
                                        element_object = element_exp.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Максимальная скорость ":
                                            max_speed = element_object[1][:-5]
                                            print(max_speed)
                                        
                                        if element_object[0] == "Разгон до 100 км/ч ":
                                            acceleration = element_object[1][:-2]
                                            print(acceleration)

                                        if element_object[0] == "Расход топлива, город/трасса/смешанный ":
                                            expenditure = element_object[1][:-9]
                                            expenditure = expenditure.split("/")
                                            expenditure = expenditure[0]
                                            try:
                                                if '.' in expenditure:
                                                    expenditure = float(expenditure)
                                                else:
                                                    expenditure = int(expenditure)
                                            except Exception as e:
                                                print(e)
                                                expenditure = None
                                            print(expenditure)

                                if element.text == "Двигатель":
                                    engine_info = parent_block.find_elements(By.CSS_SELECTOR, "li.ModificationInfo__option-hNkzE")
                                    for element_engine in engine_info:
                                        element_object = element_engine.text.split("\n")
                                        print(element_object)
                                        if element_object[0] == "Тип двигателя ":
                                            type_engine = element_object[1][:-1]
                                            print(type_engine)

                                        if element_object[0] == "Объем двигателя ":
                                            engine_capacit_sm = element_object[1][:-4]
                                            print(engine_capacit_sm)

                                        if element_object[0] == "Тип наддува ":
                                            type_of_boost = element_object[1][:-1]
                                            print(type_of_boost)

                                        if element_object[0] == "Максимальная мощность ":
                                            max_power = element_object[1].split("л.с.")
                                            max_power = max_power[0][:-1]
                                            print(max_power)

                                        if element_object[0] == "Максимальный крутящий момент ":
                                            max_torque = element_object[1].split("Н⋅м")
                                            max_torque = max_torque[0][:-1]
                                            print(max_torque)

                                        



                                    
                            # Здесь можно парсить данные со страницы объявления
                            # Здесь можно парсить данные со страницы объявления
                            print("Страница объявления загружена")
                            query = sql.SQL("""INSERT INTO main (link, name, color, car_body, tax, year_of_release, mileage, rudder, drive, transmission, condition, owners, brand_country, class, number_of_doors, number_of_seats, length, width, high, clearence, trunk_volume, curb_weight, type_of_front_suspension, type_rear_suspension, front_brakes, rear_brakes, max_speed, acceleration, expenditure, type_engine, engine_capacit_sm, engine_capacity_litr, type_of_boost, max_power, max_torque, price) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""")
                            cur.execute(query, (link, name, color, car_body, tax, year_of_release, miliage, rudder, drive, transmission, condition, owners, brand_country, class_auto, number_of_doors, number_of_seats, length, width, high, clearence, trunk_volume, curb_weight, type_of_front_suspension, type_rear_suspension, front_brakes, rear_brakes, max_speed, acceleration, expenditure, type_engine, engine_capacit_sm, engine_capacity_litr, type_of_boost, max_power, max_torque, price))
                            conn.commit()
                                    
                                    
                        except Exception as e:
                            print("Не удалось загрузить страницу объявления:", e)

                                
                        # Закрываем вкладку и возвращаемся
                        driver.close()
                        driver.switch_to.window(driver.window_handles[0])
                                
                        # Пауза между запросами
                        time.sleep(1)
            price_on_page += 500000

        except Exception as e:
            print("Ошибка:", e)

except Exception as e:
    print("Ошибка:", e)
finally:
    driver.quit()
