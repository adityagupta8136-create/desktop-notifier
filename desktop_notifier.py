import getpass
import datetime
from plyer import notification
username = getpass.getuser()
current_time= datetime.datetime.now(). strftime("%d-%m-%Y %H-%M-%S")
notification.notify(
    title = f"hello Aditya, {username}",
    message = f"all the best for future , current time is :{current_time} ",
    app_name = "Desktop Notifier ",
    timeout = 10
)
