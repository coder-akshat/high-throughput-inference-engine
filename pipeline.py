import queue
import threading
import time
from llama_cpp import Llama

# 1. In-Memory Request Buffer (Simulates Streaming Ingestion Broker)
request_queue = queue.Queue(maxsize=10)
BATCH_SIZE = 3  # The core engineering metric: Wait until we have 3 requests, then process together
MAX_WAIT_TIME = 2.0  # Max seconds to wait for a batch before timing out

# 2. Initialize the Engine
print("Initializing Production-Grade Local Inference Engine...")
llm = Llama.from_pretrained(
    repo_id="bartowski/SmolLM2-135M-Instruct-GGUF",
    filename="SmolLM2-135M-Instruct-Q4_K_M.gguf",
    verbose=False
)

# 3. Simulated High-Throughput Producer (Multiple users hitting the system simultaneously)
def user_traffic_simulator():
    incoming_requests = [
        {"id": 1, "text": "Can you check if this transaction looks fraudulent?"},
        {"id": 2, "text": "System error 500 detected on the payment gateway checkout."},
        {"id": 3, "text": "User login successful from a new unrecognized IP address."},
        {"id": 4, "text": "Password reset link requested by administrator account."},
        {"id": 5, "text": "Database read timeout occurred on cluster shard 3."}
    ]
    for req in incoming_requests:
        print(f"[Traffic Influx] User-{req['id']} submitted payload to buffer.")
        request_queue.put(req)
        time.sleep(0.4)  # High frequency ingestion arrival rate

# 4. The Advanced Batching Scheduler & Inference Coordinator
def dynamic_batch_processor():
    while True:
        batch = []
        start_wait = time.time()
        
        # Core Algorithmic Logic: Collect requests until BATCH_SIZE is hit OR timeout occurs
        while len(batch) < BATCH_SIZE and (time.time() - start_wait) < MAX_WAIT_TIME:
            try:
                # Wait for a short duration for the next item
                time_left = MAX_WAIT_TIME - (time.time() - start_wait)
                if time_left > 0:
                    req = request_queue.get(timeout=max(0.01, time_left))
                    batch.append(req)
                    request_queue.task_done()
            except queue.Empty:
                break
        
        if not batch:
            # Check if producer is done and queue is permanently empty
            if not producer_thread.is_alive():
                break
            continue

        print(f"\n[Scheduler] ─── Dynamic Batch Formed! Size: {len(batch)} ───")
        
        # Construct a combined optimization prompt to simulate vectorized execution
        combined_prompt = ""
        for i, req in enumerate(batch):
            combined_prompt += f"Task {i+1}: Classify safety of log: '{req['text']}'. "
            
        # Execute vectorized matrix evaluation
        start_inference = time.time()
        output = llm(f"<|user|>\n{combined_prompt}<|assistant|>\n", max_tokens=40)
        latency = time.time() - start_inference
                # Execute vectorized matrix evaluation
        start_inference = time.time()
        output = llm(f"<|user|>\n{combined_prompt}<|assistant|>\n", max_tokens=40)
        latency = time.time() - start_inference
        
        # Calculate crucial Systems Engineering metrics
        throughput = len(batch) / latency
        print(f"[Engine Output] Processed batch in {latency:.3f}s | System Throughput: {throughput:.2f} req/sec")
        
        # Safely extract text whether output is a list or dictionary dict structure
        try:
            if isinstance(output, list):
                response_text = output[0]['choices'][0]['text'].strip()
            else:
                response_text = output['choices'][0]['text'].strip()
        except (KeyError, IndexError, TypeError):
            response_text = str(output)
            
        print(f"[Raw Payload Response]: {response_text}\n")

# 5. Start Execution
producer_thread = threading.Thread(target=user_traffic_simulator)
consumer_thread = threading.Thread(target=dynamic_batch_processor)

consumer_thread.start()
producer_thread.start()

producer_thread.join()
consumer_thread.join()
print("--- Engine execution fully terminated safely! ---")
