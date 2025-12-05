import threading
import time
import random


CAPACIDADE_RECURSO = 3
semaforo = threading.Semaphore(CAPACIDADE_RECURSO)

def acessar_recurso(id_thread):
    """Função que simula o acesso a um recurso limitado."""
    
    print(f"Thread {id_thread}: Tentando acessar o recurso...")
    
    
    semaforo.acquire()
    
    try:
        print(f"Thread {id_thread}: *** ACESSOU o recurso. Permissões restantes: {semaforo._value} ***")
        
        
        tempo_uso = random.uniform(1, 3)
        time.sleep(tempo_uso)
        
        print(f"Thread {id_thread}: Liberando o recurso após {tempo_uso:.2f} segundos.")
        
    finally:
        
        semaforo.release()

def executar_teste_semaforo():
    """Função auxiliar para executar o teste com 10 threads."""
    
    threads = []
    num_threads = 10
    
    print(f"--- Executando Teste de Semáforo de Contagem (Capacidade: {CAPACIDADE_RECURSO}) ---")
    
    
    for i in range(1, num_threads + 1):
        thread = threading.Thread(target=acessar_recurso, args=(i,))
        threads.append(thread)
        thread.start()
        
    
    for thread in threads:
        thread.join()
        
    print("\n--- Todos os acessos ao recurso foram concluídos. ---")

if __name__ == "__main__":
    executar_teste_semaforo()