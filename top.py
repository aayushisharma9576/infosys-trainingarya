import smtplib


sender = 'ayushisharma9576@gmail.com'
reciever = 'yanamidha1@gmail.com'
password = 'Ayushii@95766'
message = "hdhdendndbnd"


server = smtplib.SMTP('smtp.gmail.com', 587)

server.starttls()

server.login(sender, password)

server.sendmail(sender, reciever, message)

server.quit()

print("Email sent successfully!")
