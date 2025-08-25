import psutil
import csv
import time
from datetime import datetime

arquivo_csv = "monitoramento.csv"


cabecalho = ["user", " timestamp", " cpu", " ram", " disco"]
try:
    with open(arquivo_csv, "x", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(cabecalho)
except FileExistsError:
    pass 

print("Iniciando monitoramento...")
while True:
    user = psutil.users()[0].name
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cpu = psutil.cpu_percent(interval=1)  
    ram = psutil.virtual_memory().percent  
    disco = psutil.disk_usage("/").percent  


    # Salva no CSV
    with open(arquivo_csv, "a", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow([user, timestamp, cpu, ram, disco])

    print(f"\n Usuário: {user} | {timestamp} | CPU: {cpu}% | RAM: {ram}% | Disco: {disco}% |")
  

    for proc in psutil.process_iter(['timestamp','pid', 'name', 'cpu_percent', 'status']):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if proc.info['status'] == 'running':
                print(proc.info)
              
                with open(arquivo_csv, "a", newline="") as f:
                     writer = csv.writer(f, delimiter=";")
                     writer.writerow([proc.info, timestamp])
                #print(proc.info['status'])
                     time.sleep(1)
