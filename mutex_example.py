import threading
import time


contador = 0

mutex = threading.Lock()

def incrementar_sem_mutex():
    """Função que incrementa o contador sem usar Mutex, causando uma condição de corrida."""
    global contador
    
    
    valor_local = contador
    time.sleep(0.001) 
    contador = valor_local + 1

def incrementar_com_mutex():
    """Função que incrementa o contador usando Mutex para garantir a exclusão mútua."""
    global contador
    
    
    mutex.acquire()
    try:
        
        valor_local = contador
        time.sleep(0.001) 
        contador = valor_local + 1
    finally:
        
        mutex.release()

def executar_teste(funcao_incremento, nome_teste):
    """Função auxiliar para executar o teste com 100 threads."""
    global contador
    contador = 0
    
    threads = []
    num_threads = 100
    
    print(f"\n--- Executando Teste: {nome_teste} ---")
    
    # Cria e inicia as threads
    for _ in range(num_threads):
        thread = threading.Thread(target=funcao_incremento)
        threads.append(thread)
        thread.start()
        
    
    for thread in threads:
        thread.join()
        
    print(f"Valor final do contador: {contador}. (Esperado: {num_threads})")
    if contador != num_threads:
        print("!!! Condição de Corrida detectada. O valor está incorreto.")
    else:
        print("Sucesso. O valor está correto.")

if __name__ == "__main__":
    
    executar_teste(incrementar_sem_mutex, "Incremento SEM Mutex")
    
    executar_teste(incrementar_com_mutex, "Incremento COM Mutex")