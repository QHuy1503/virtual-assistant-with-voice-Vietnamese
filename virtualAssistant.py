from robot_speak import robot_speak
from robot_listen import robot_listen
from datetime import datetime
from datetime import date
from youtube_search import YoutubeSearch
from googletrans import Translator
from unidecode import unidecode
import time
import os
import webbrowser
import smtplib
import requests
import json 
import urllib.request
import ctypes
import wikipedia
import mysql.connector
import serial


def stop():
    robot_speak("Xin chào và hẹn gặp lại.")


def voice_recognizer():
    for i in range(3):
        you = robot_listen()
        if you:
            return str.lower(you)
        elif i < 2:
            robot_speak("Bạn có thể nói lại được không, tôi không nghe rõ.")
    time.sleep(3)
    stop()
    return 0


def greeting(your_name):
    now = datetime.now()
    hour = int(now.strftime('%H'))
    if(hour < 11):
        robot_speak("Chào buổi sáng. Hãy nhớ ăn sáng để có năng lượng cho một ngày làm việc hiệu quả nhé."+ your_name)
    elif(11 < hour < 18):
        robot_speak("Chào buổi chiều. Bạn đã lên kế hoạch cho buổi chiều chưa." + your_name)  
    else:
        robot_speak("Chào buổi tối. Ngày hôm nay của bạn thế nào. Nếu có chuyện phiền lòng thì có thể tâm sự với tôi." + your_name)


def get_time(you):
    now = datetime.now()
    if "bây giờ" in you:
        robot_speak("Hiện tại bây giờ là %d giờ %d phút %d giây." %(now.hour, now.minute, now.second) )
    elif "ngày" in you:
        robot_speak("Hôm nay là ngày %d tháng %d năm %d." %(now.day, now.month, now.year))
    else:
        robot_speak("Robot chưa hiểu bạn đang nói gì.")


def open_app(you):
    if "google" in you:
        robot_speak("Mở Google Chrome")
        os.system("C:\\Users\\USER\\Desktop\\GoogleChrome.lnk")
    elif "word" in you:
        robot_speak("Mở Microsoft Word")
        os.system("C:\\Users\\USER\\Desktop\\office\\Word.lnk")
    elif "excel" in you:
        robot_speak("Mở Microsoft Excel")
        os.system("C:\\Users\\USER\\Desktop\\office\\Excel.lnk")
    elif "powerpoint" in you:
        robot_speak("Mở Microsoft PowerPoint")
        os.system("C:\\Users\\USER\\Desktop\\office\\PowerPoint.lnk")
    elif "facebook" in you:
        robot_speak("Mở Facebook")
        os.system("C:\\Users\\USER\\Desktop\\Tools\\Facebook.lnk")
    elif "zalo" in you:
        robot_speak("Mở Zalo")
        os.system("C:\\Users\\USER\\Desktop\\Tools\\Zalo.lnk")
    else:
        robot_speak("Tôi chưa được lập trình để mở ứng dụng này. Hãy nâng cấp cho tôi.")


# def open_web(you):
#     ten_web = you.split("mở trang web")[1]
#     new_string = ten_web.replace(" ", "")
#     new_string = new_string.replace("chấm", ".")
#     print(unidecode(new_string))
#     regex = re.search(r"mở trang web (.+)", you, re.IGNORECASE)
#     regex = re.search(f"mở trang web" + '(.+)')
#     if new_string:
#         domain = regex.group(1)
#         domain = new_string
#         url = "https://www." + domain
#         webbrowser.open(url)
#         robot_speak("Trang Web bạn yêu cầu đã được mở.")
#         return True
#     else:
#         return False


def open_web(you):
    ten_web = you.split("mở trang web")[1]
    new_string = ten_web.replace(" ", "")
    new_string = new_string.replace("chấm", ".")
    domain = unidecode(new_string)
    print(domain)
    if domain:
        url = "https://" + domain
        webbrowser.open(url)
        robot_speak("Trang Web bạn yêu cầu đã được mở.")
        return True
    else:
        return False


def search_in_google(you):
    search_for = str(you).split("kiếm", 1)[1]
    url = f"https://www.google.com/search?q={search_for}"
    webbrowser.open(url)
    robot_speak("Đây là thứ bạn cần tìm.")


def handle_send_mail(email_address):
    robot_speak("Tiêu đề của email bạn muốn gửi đi là gì?")
    subject = robot_listen()
    robot_speak("Nội dung bạn muốn gửi đi là gì?")
    content = robot_listen()
    with smtplib.SMTP("smtp.gmail.com", 587) as mail:
        mail.ehlo()
        mail.starttls()
        mail.login("hhuy150303@gmail.com", "deqqeavrlxjiqgmz")
        message = f"Subject: {subject}\n\n{content}"
        mail.sendmail("hhuy150303@gmail.com", email_address, message.encode("utf-8"))
        mail.close()
    robot_speak("Mail đã được gửi đi. Bạn vui lòng kiểm tra lại.")

                
def send_mail():
    robot_speak("Bạn muốn gửi mail cho ai?")
    send_to = robot_listen()
    if "huy" in send_to:
        handle_send_mail("huynhquanghuyhs@gmail.com")
    elif "trâm" in send_to:
        handle_send_mail("tram170103@gmail.com")
    elif "nghĩa" in send_to:
        handle_send_mail("nghialezsm@gmail.com")
    elif "khương" in send_to:
        handle_send_mail("khuongtranhuynh@gmail.com")
    elif "nam" in send_to:
        handle_send_mail("nnam7169@gmail.com")
    elif "quỳnh" in send_to:
        handle_send_mail("quynh21072006158@vnkgu.edu.vn")
    elif "thanh tú" in send_to:
        handle_send_mail("tu21072006152@vnkgu.edu.vn")
    elif "phát" in send_to:
        handle_send_mail("phat21072006138@vnkgu.edu.vn")
    else:
        robot_speak("Robot không biết bạn gửi mail cho ai cả.")


def check_weather():
    robot_speak("Bạn muốn xem thời tiết ở nơi nào.")
    open_weather_url = "https://api.openweathermap.org/data/2.5/weather?"
    city = robot_listen()
    if not city:
        pass
    api_key = "ec0a631747f6ef4ef9840b72887568f4"
    call_url = open_weather_url + "appid=" + api_key + "&q=" + city + "&units=metric&lang=vi"    
    reply = requests.get(call_url)
    data = reply.json()
    if(data["cod"] != "404"):
        wthr_city = data["main"]
        nhiet_do_hien_tai = wthr_city["temp"]
        do_am_khong_khi = wthr_city["humidity"]
        ap_suat_khong_khi = wthr_city["pressure"]
        wthr = data["weather"]
        mo_ta_thoi_tiet = wthr[0]["description"]
        suntime = data["sys"]
        sunrise = datetime.fromtimestamp(suntime["sunrise"])
        sunset = datetime.fromtimestamp(suntime["sunset"])
        now = datetime.now()
        content = f"""
        Hôm nay là ngày {now.day} tháng {now.month} năm {now.year}
        Mặt trời mọc vào lúc {sunrise.hour} giờ {sunrise.minute} phút
        Mặt trời lặn vào lúc {sunset.hour} giờ {sunset.minute} phút
        Nhiệt độ hiện tại là {nhiet_do_hien_tai} độ C
        Độ ẩm không khí là {do_am_khong_khi} %
        Áp suất không khí là {ap_suat_khong_khi} héc tơ Pascal
        Thời tiết hôm nay sẽ có {mo_ta_thoi_tiet}
        """
        robot_speak(content)
    else:
        robot_speak("Nơi bạn cần tìm hiện chưa được trang OpenWeather hổ trợ.")


def search_youtube():
    robot_speak("Bạn muốn xem gì trên Youtube")
    search = robot_listen()
    url = f"https://www.youtube.com/search?q={search}"
    webbrowser.get().open(url)
    robot_speak("Đây là thứ bạn muốn xem")


def search_youtube_and_open_video():
    robot_speak("Bạn muốn xem video gì?")
    search = robot_listen()
    while True:
        ketqua = YoutubeSearch(search, max_results=10).to_dict()
        if ketqua:
            break
    url = f"https://www.youtube.com" + ketqua[0]['url_suffix']
    webbrowser.get().open(url)
    robot_speak("Đây là video bạn muốn tìm.")


def change_wallpaper():
    api_key = "JiWeXonfC6w44Cypkl_zRSSHwfsjIC6_2QgQJNDE1hQ"
    url = 'https://api.unsplash.com/photos/random?client_id=' + api_key
    file_img = urllib.request.urlopen(url)
    data = file_img.read()
    file_img.close()
    json_to_dict = json.loads(data)
    pic = json_to_dict['urls']['full']
    urllib.request.urlretrieve(pic, "D:\wallpaper_for_VirtualAssistant\img_changeWallpaper")  # hàm urlretrieve sẽ sao chép tấm ảnh và lưu vào thư mục được chỉ định.
    img = os.path.join("D:\wallpaper_for_VirtualAssistant\img_changeWallpaper")
    ctypes.windll.user32.SystemParametersInfoW(20, 0, img)
    robot_speak("Hình nền máy tính của bạn đã được thay đổi.")


def read_news():
    robot_speak("Tin tức mà bạn muốn xem là gì")
    news = robot_listen()
    url = f"https://timkiem.vnexpress.net/?q={news}"
    webbrowser.open(url)
    robot_speak("Đây là tin tức được lấy từ nguồn Vnexpress mà bạn cần tìm.")


def robot_tell_me():
    wikipedia.set_lang('vi')
    try: 
        robot_speak("Bạn muốn tôi đọc gì cho bạn nghe.")
        search = robot_listen()
        contents = wikipedia.summary(search).split('\n')
        robot_speak(contents[0])
        for content in contents:
            robot_speak("Bạn có muốn nghe thêm không ?")
            tra_loi = robot_listen()
            if "có" not in tra_loi:
                break
            robot_speak(content)
        robot_speak("Tôi đã đọc xong nội dung bạn cần tìm.")
    except:
        robot_speak("Tôi chưa đủ thông minh để nói cho bạn biết nội dung bạn cần tìm.")


def tinh_tong(a, b):
    return a + b

def tinh_hieu(a, b):
    return a - b

def tinh_tich(a, b):
    return a * b

def tinh_thuong(a, b):
    if b != 0:
        return a / b
    else:
        return "Không thể chia cho 0."

def luy_thua(a, b):
    return a ** b

def calculator():
    robot_speak("Bạn cần tính toán những gì.")
    you = robot_listen()

    if "+" in you: 
        so_a = float(you.split("+")[0].strip())
        so_b = float(you.split("+")[1].strip())
        ket_qua = tinh_tong(so_a, so_b)
        robot_speak(f"Tổng của {so_a} và {so_b} là: {ket_qua}")
    elif "-" in you:
        so_a = float(you.split("-")[0].strip())
        so_b = float(you.split("-")[1].strip())
        ket_qua = tinh_hieu(so_a, so_b)
        robot_speak(f"Hiệu của {so_a} và {so_b} là: {ket_qua}")
    elif "x" in you:
        so_a = float(you.split("x")[0].strip())
        so_b = float(you.split("x")[1].strip())
        ket_qua = tinh_tich(so_a, so_b)
        robot_speak(f"Tích của {so_a} và {so_b} là: {ket_qua}")
    elif "chia" in you:
        so_a = float(you.split("chia")[0].strip())
        so_b = float(you.split("chia")[1].strip())
        ket_qua = tinh_thuong(so_a, so_b)
        robot_speak(f"Thương của {so_a} và {so_b} là: {ket_qua}")
    elif "mũ" in you:
        so_a = you.split("mũ")[0].strip()
        so_b = you.split("mũ")[1].strip()
        ket_qua = luy_thua(so_a, so_b)
        robot_speak(f"{so_a} mũ {so_b} là: {ket_qua}")

def ketnoiCSDL():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="lichtrinh_trolyao"
    )
    return conn


def tao_lich_trinh():
    conn = ketnoiCSDL()
    robot_speak("Lịch trình mới của bạn là vào ngày tháng năm nào.")
    you = robot_listen()   
    ngay = you.split()[1].strip() + "/" + you.split()[3].strip() + "/" + you.split()[5].strip()
    robot_speak("Lịch trình mới của bạn bắt đầu lúc mấy giờ")
    gio = robot_listen()
    gio = gio.split("lúc")[1]
    robot_speak("Nội dung lịch trình là gì.")
    noi_dung = robot_listen()
    ngay_gio = datetime.strptime(ngay + " " + gio, "%d/%m/%Y %H:%M")
    sql = "INSERT INTO lichtrinh (ngay_gio, noi_dung) VALUES (%s, %s)"
    val = (ngay_gio, noi_dung)
    cursor = conn.cursor()
    cursor.execute(sql, val)
    conn.commit()
    conn.close()
    robot_speak("Lịch trình đã được lưu trữ thành công.")


def get_lich_trinh(ngay):
    conn = ketnoiCSDL()
    select_query = f"SELECT id, ngay_gio, noi_dung FROM lichtrinh WHERE DATE(ngay_gio) = '{ngay}'"
    cursor = conn.cursor()
    cursor.execute(select_query)
    lichtrinh = cursor.fetchall()
    return lichtrinh

 
def ktr_lich_trinh():
    robot_speak("Bạn muốn kiểm tra lịch trình của ngày nào.")
    you = robot_listen()
    if "hôm nay" in you:
        today = date.today()
        lichtrinh = get_lich_trinh(today)
        robot_speak("Lịch trình của hôm nay là.")
        for i in lichtrinh:
            id = i[0] 
            ngay_gio = i[1]
            noi_dung = i[2]
            ngay_gio = ngay_gio.strftime("%H:%M:%S")
            robot_speak(f"Vào lúc {ngay_gio} thực hiện công việc: {noi_dung}")
    elif "ngày" in you:
        you = you.split()[5].strip() + "-" + you.split()[3].strip() + "-" + you.split()[1].strip()
        lichtrinh = get_lich_trinh(you)
        robot_speak(f"Lịch trình của ngày {you} là.")
        for i in lichtrinh:
            id = i[0] 
            ngay_gio = i[1]
            noi_dung = i[2]
            ngay_gio = ngay_gio.strftime("%H:%M:%S")
            robot_speak(f"Vào lúc {ngay_gio} thực hiện công việc: {noi_dung}")


def translate_to_VN(text):
    translator = Translator()
    translation = translator.translate(text, src='en', dest='vi')
    translated_text = translation.text
    return translated_text


def dich_ngon_ngu():
    robot_speak("Bạn muốn dịch nội dung gì sang Tiếng Việt.")
    you = robot_listen()
    text = translate_to_VN(you)
    robot_speak(f"Nội dung vừa được dịch nghĩa là {text}")


def read_tem_of_ntc():
    ser = serial.Serial("COM9", 9600)
    time.sleep(2)
    while True:
        while ser.inWaiting() == 0:
            pass
        ser.write('t'.encode())
        data = ser.readline()
        data = str(data, 'utf-8')
        val_ntc = data.strip('\r\n')
        print("Nhiệt độ NTC =", val_ntc, "\n")
        robot_speak(f"Nhiệt độ phòng hiện tại là {val_ntc} độ C")
        break
        # tg = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        # conn = ketnoiCSDL()
        # sql = "INSERT INTO sensor_ntc (val_ntc, time) VALUES (%(val_ntc)s, %(time)s)"
        # val = {"val_ntc": val_ntc, "time": str(tg)} 
        # cursor = conn.cursor()
        # cursor.execute(sql, val)
        # conn.commit()
        # conn.close()


def robot_brain():
    robot_speak("Xin chào. Bạn tên là gì?")
    your_name = robot_listen()
    if(your_name):
        robot_speak(f"Chào {your_name}. Bạn muốn tôi làm gì?")
        while True:
            you = voice_recognizer()
            if not you:
                break
            elif "tạm biệt" in you or "bai bai" in you or "kết thúc" in you or "dừng lại" in you or "stop" in you or "hẹn gặp lại" in you:
                stop()
                break
            elif "chào" in you:
                greeting(your_name)
            elif "hiện tại" in you:
                get_time(you)
            elif "mở ứng dụng" in you or "mở app" in you:
                open_app(you)
            elif "mở trang web" in you:
                open_web(you)
            elif "tìm kiếm" in you:
                search_in_google(you)
            elif "gửi mail" in you or "gmail" in you or "email" in you:
                send_mail()
            elif "thời tiết" in you:
                check_weather()
            elif "mở youtube" in you:
                search_youtube()
            elif "xem video" in you:
                search_youtube_and_open_video()
            elif "đổi hình nền" in you:
                change_wallpaper()
            elif "xem tin tức" in you:
                read_news()
            elif "nói chuyện với tôi" in you:
                robot_tell_me()
            elif "máy tính" in you or "tính toán" in you:
                calculator()
            elif "lịch trình" in you:
                if "tạo" in you or "đặt" in you or "thêm" in you:
                    tao_lich_trinh()
                elif "kiểm tra" in you:
                    ktr_lich_trinh()
            elif "dịch" in you:
                dich_ngon_ngu()
            elif "nhiệt độ phòng" in you:
                read_tem_of_ntc()

robot_brain()

