import time
import datetime

robots = [{'id': "r1", 'status': 'idle'},{'id': "r2", 'status': 'idle'}]  # List of robot dictionaries
workers = [{'id':"w1", 'status': 'idle'},{'id': "w2", 'status': 'idle'}]  # List of worker dictionaries
tasks = []  # List of task dictionaries
max_time = 5
elapsed = 0
start_time = time.time()

def add_robot(robot_id):
    """Add a new robot to the robots list if the ID is unique."""
    for robot in robots:
        if robot['id'] == robot_id: 
            print("robots already exists")
            return
    else:
        new_robot = {'id': robot_id, 
                     'status': 'idle',
                     'task':''}
        robots.append(new_robot)
        return robots
    # Your logic here
    



def remove_robot(robot_id):
    """Remove a robot only if it exists and is idle."""
    for robot in robots:
        if robot['id'] == robot_id:
            if robot['status'] == 'idle':
                robots.remove(robot)
                return robots
            else:
                print("robot is busy")
                return None
    else:
        print("robot does not exist")
        return None
    
    


def add_worker(worker_id):
    """Add a new worker to the workers list if the ID is unique."""
    for worker in workers:
            if worker['id'] == worker_id: 
                print("worker already exists")
                return
    else:
        new_worker = {'id': worker_id, 
                      'status': 'idle',
                      'task':''}
        workers.append(new_worker)
        return workers
    # Your logic here
    


def remove_worker(worker_id):
    """Remove a worker only if it exists and is idle."""
    for worker in workers:
        if worker["id"] == worker_id:
             if worker["status"] == "idle":
                workers.remove(worker)
                return workers
             else:
                print("worker is busy")
                return None
    else:
        print("worker does not exists")
        return None
    # Your logic here

inventory = {}  # Dictionary {item_name: quantity}

def load_inventory(filename=r"C:\Users\raiha\Downloads\python assignment\inventory.txt"):
    """Load inventory from a text file into the inventory dictionary."""
    with open(filename) as f:
        for line in f:
            (item_name, quantity) = line.strip() and line.split(",")
            inventory[(item_name)] = quantity
        return inventory
    pass

def update_stock(item_name,inventory):
    """Update stock quantity for an item, or add it if it doesn't exist."""
    if item_name in inventory:
        updated = input("what is the updated quantity: ")
        inventory.update({item_name:updated})
    else:
        print("item does not exist.")
        added_item = input("add the item: ")
        added_quantity = input("add the quantity: ")
        inventory[added_item] = added_quantity
    pass

def assign_task(robots,tasks,task_type,workers,elapsed):
    """Assign an available robot and worker to a task."""
    temp_robot = None
    for robot in robots: #find the idle robot
        if robot['status'] == 'idle': 
            temp_robot = robot
            break
        
    temp_worker = None
    for worker in workers:#find the idle worker
        if worker['status'] == 'idle': 
            temp_worker = worker
            break         

    if temp_robot is None or temp_worker is None:
        print("no free robots and workers")
        return None

    start = time.time()
    temp_robot['status'] = 'busy'
    temp_robot['task'] = task_type
    temp_worker['status'] = 'busy'
    temp_worker['task'] = task_type
    
    new_task = {'task': temp_robot['task'], #creates a new task dict in the list
                'robot': temp_robot['id'],
                'worker': temp_worker['id'],
                'start_time':time.time(),
                'status':'in progress'}
    
    tasks.append(new_task)
    return tasks
    

def check_status(robots,workers,tasks):
    """Update the status of tasks and free up robots/workers when done."""
    now = time.time() #creates a timer
    completed_any = False
    
    for task in tasks:
        if task.get("status") == "in progress":
            elapsed = now - task.get("start_time", now)
            duration = task.get("duration", 5)

            if elapsed >= duration:
                task["status"] = "completed"
                completed_any = True
                print(f"Task '{task['task']}' completed after {elapsed:.1f}s.")
            
                for robot in robots:
                    if robot["id"] == task["robot"]: #once completed,sets the status to idle
                        robot["status"] = "idle"
                        robot["task"] = ""
                        print("bust robot has been freed")
                        break

                for worker in workers:
                    if worker['id'] == task["worker"]: 
                        worker['status'] = 'idle'
                        worker["task"] = ""
                        print("busy worker has been freed")
                        break
                    
                for task in tasks:
                    if task['status'] == 'busy':
                        task['status'] = 'completed'
                        print(f"{task['task']} has been completed")
    if not completed_any:
        print("No completed tasks.") 

def display_status(robots,workers,inventory,tasks):
    """Print current status of robots, workers, inventory, and tasks."""
    print("--- Current Status ---")
    
    print("Robots: ") #print robots
    
    for robot in robots:
        if robot.get("status") == 'busy' and robot.get("task"):
            print(f" - ID: {robot['id']} | Status: {robot['status']} | task: {robot['task']}")
        else:
            print(f" - ID: {robot['id']} | Status: {robot['status']}")
        pass
    
    print("Workers: ") #prints workers
    for worker in workers:
        if worker.get("status") == 'busy' and worker.get("task"):
            print(f" - ID: {worker['id']} | Status: {worker['status']} | task: {worker['task']}")
        else:
            print(f" - ID: {worker['id']} | Status: {worker['status']}")
        pass

    print("Inventory: ") #loads inventory
    for item, count in inventory.items():
        print(f"* Item: {item} | Stock: {count.strip()}")

    now = time.time()
    print("Active tasks: ") #active tasks
    for task in tasks:
        if task.get("status") == "in progress":
            elapsed = now - task.get("start_time", now)
            duration = task.get("duration", 5)
            print(
                f" - Task: {task['task']} | Robot: {task['robot']} | Worker: {task['worker']} | "
                f"Elapsed: {elapsed:.1f}s / {duration}s | Status: {task['status']}"
            )
    print("\n")
    
    print("Completed tasks:")
    for task in tasks:
        if task.get("status") == "completed":
            print(
                f" - Task: {task['task']} | Robot: {task['robot']} | Worker: {task['worker']} | "
                f"Status: {task['status']}"
            )

def generate_report(filename="daily_report.txt"):
    now = datetime.datetime.now()
    
    with open(filename, "w") as file: 
        file.write("--- Warehouse Daily Report ---\n")
        file.write(f"Date: {now.strftime('%x')}\n")
        file.write(f"Time: {now.strftime('%X')}\n") #time and date
        
        for task in tasks:
                if task.get("status") == "completed":
                    print(
                        f" - Task: {task['task']} | Robot: {task['robot']} | Worker: {task['worker']} | "
                        f"Status: {task['status']}"
                    )
        
        
        file.write("--- Final Inventory Stock ---\n")
        for item, count in inventory.items():
                file.write(f"* Item: {item} | Stock: {count.strip()}\n")


def main():
    global inventory
    inventory = load_inventory() #main function to let the user pick the several functions he can chose

    while True:
        print("\n=== Automated Warehouse Control System ===")
        print("1. Add Robot")
        print("2. Remove Robot")
        print("3. Add Worker")
        print("4. Remove Worker")
        print("5. Update Inventory Stock")
        print("6. Assign Task")
        print("7. Check Task Status (Complete Elapsed Tasks)")
        print("8. Display Real-Time Status")
        print("9. Generate Daily Report")
        print("0. Exit")

        choice = input("enter an option from 0-9: \n").strip()
        if choice == "1":
            robot_id = input("Enter unique robot ID: ").strip()
            add_robot(robot_id)

        elif choice == "2":
            robot_id = input("Enter robot ID to remove: ").strip()
            remove_robot(robot_id)

        elif choice == "3":
            worker_id = input("Enter unique worker ID: ").strip()
            add_worker(worker_id)

        elif choice == "4":
            worker_id = input("Enter worker ID to remove: ").strip()
            remove_worker(worker_id)

        elif choice == "5":
            item_name = input("enter the item: ").strip()
            inventory = load_inventory()
            update_stock(item_name,inventory)
        
        elif choice == "6":
            task_type = input("enter a task: ").strip()
            assign_task(robots,tasks,task_type,workers,elapsed)
        
        elif choice == "7":
            check_status(robots,workers,tasks)
        
        elif choice == "8":
            display_status(robots,workers,inventory,tasks)
        
        elif choice == "9":
            filename = "daily_report.txt" 
            generate_report(filename)
           
            with open("daily_report.txt", "r") as report_file:
                print(report_file.read())
        
        elif choice == "0":
            print("exiting bye")
            break
        else:
            print("unsuitable input")

if __name__ == "__main__":
    main()

