"""
Dining Philosophers Problem - Classic Concurrency Problem

Five philosophers sit at a table with five forks. Each philosopher alternates
between thinking and eating. To eat, a philosopher needs two forks (left and right).
The challenge is to avoid deadlock and starvation.
"""

import threading
import time
import random
from typing import List, Optional
from dataclasses import dataclass
from enum import Enum
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class PhilosopherState(Enum):
    THINKING = "thinking"
    HUNGRY = "hungry"
    EATING = "eating"


@dataclass
class Philosopher:
    id: int
    state: PhilosopherState = PhilosopherState.THINKING
    meals_eaten: int = 0


class DiningPhilosophersNaive:
    """
    Naive solution - can deadlock!
    Each philosopher picks up left fork then right fork.
    """

    def __init__(self, n: int = 5):
        self.n = n
        self.forks = [threading.Lock() for _ in range(n)]
        self.philosophers = [Philosopher(i) for i in range(n)]
        self.running = False

    def pickup_forks(self, i: int) -> None:
        left = i
        right = (i + 1) % self.n
        self.forks[left].acquire()
        time.sleep(0.001)  # Increase deadlock chance
        self.forks[right].acquire()

    def putdown_forks(self, i: int) -> None:
        left = i
        right = (i + 1) % self.n
        self.forks[left].release()
        self.forks[right].release()

    def philosopher_routine(self, i: int) -> None:
        while self.running:
            # Think
            self.philosophers[i].state = PhilosopherState.THINKING
            time.sleep(random.uniform(0.1, 0.5))

            # Eat
            self.philosophers[i].state = PhilosopherState.HUNGRY
            self.pickup_forks(i)

            self.philosophers[i].state = PhilosopherState.EATING
            self.philosophers[i].meals_eaten += 1
            time.sleep(random.uniform(0.05, 0.2))

            self.putdown_forks(i)


class DiningPhilosophersResourceHierarchy:
    """
    Solution: Resource Hierarchy (ordering)
    Always pick up lower-numbered fork first.
    """

    def __init__(self, n: int = 5):
        self.n = n
        self.forks = [threading.Lock() for _ in range(n)]
        self.philosophers = [Philosopher(i) for i in range(n)]
        self.running = False

    def pickup_forks(self, i: int) -> None:
        left = i
        right = (i + 1) % self.n

        # Always acquire lower-numbered fork first
        first, second = (left, right) if left < right else (right, left)

        self.forks[first].acquire()
        self.forks[second].acquire()

    def putdown_forks(self, i: int) -> None:
        left = i
        right = (i + 1) % self.n
        self.forks[left].release()
        self.forks[right].release()

    def philosopher_routine(self, i: int) -> None:
        while self.running:
            self.philosophers[i].state = PhilosopherState.THINKING
            time.sleep(random.uniform(0.1, 0.5))

            self.philosophers[i].state = PhilosopherState.HUNGRY
            self.pickup_forks(i)

            self.philosophers[i].state = PhilosopherState.EATING
            self.philosophers[i].meals_eaten += 1
            time.sleep(random.uniform(0.05, 0.2))

            self.putdown_forks(i)


class DiningPhilosophersWaiter:
    """
    Solution: Waiter/Arbitrator
    A central mutex limits concurrent eaters to n-1.
    """

    def __init__(self, n: int = 5):
        self.n = n
        self.forks = [threading.Lock() for _ in range(n)]
        self.waiter = threading.Semaphore(n - 1)  # Max n-1 eaters
        self.philosophers = [Philosopher(i) for i in range(n)]
        self.running = False

    def pickup_forks(self, i: int) -> None:
        self.waiter.acquire()
        left = i
        right = (i + 1) % self.n
        self.forks[left].acquire()
        self.forks[right].acquire()

    def putdown_forks(self, i: int) -> None:
        left = i
        right = (i + 1) % self.n
        self.forks[left].release()
        self.forks[right].release()
        self.waiter.release()

    def philosopher_routine(self, i: int) -> None:
        while self.running:
            self.philosophers[i].state = PhilosopherState.THINKING
            time.sleep(random.uniform(0.1, 0.5))

            self.philosophers[i].state = PhilosopherState.HUNGRY
            self.pickup_forks(i)

            self.philosophers[i].state = PhilosopherState.EATING
            self.philosophers[i].meals_eaten += 1
            time.sleep(random.uniform(0.05, 0.2))

            self.putdown_forks(i)


class DiningPhilosophersChandyMisra:
    """
    Solution: Chandy-Misra (distributed, no central authority)
    Each fork is either clean or dirty. Requests passed along.
    """

    def __init__(self, n: int = 5):
        self.n = n
        # Fork state: (owner, clean) - None if on table
        self.forks = [{'owner': None, 'clean': True, 'lock': threading.Lock()} for _ in range(n)]
        self.philosophers = [Philosopher(i) for i in range(n)]
        self.running = False

        # Initially all forks clean, philosopher 0 has fork 0, etc.
        for i in range(n):
            self.forks[i]['owner'] = i

    def request_fork(self, phil_id: int, fork_id: int) -> bool:
        """Request a fork from neighbor. Returns True if obtained."""
        fork = self.forks[fork_id]
        with fork['lock']:
            if fork['owner'] == phil_id:
                return True  # Already have it

            if fork['clean']:
                # Fork is clean and available
                fork['owner'] = phil_id
                fork['clean'] = False
                return True

            # Fork is dirty (with neighbor), request from neighbor
            neighbor = fork['owner']
            # In real implementation, send message to neighbor
            # Here we simulate by waiting
            return False

    def release_fork(self, phil_id: int, fork_id: int) -> None:
        """Release fork, mark clean."""
        fork = self.forks[fork_id]
        with fork['lock']:
            if fork['owner'] == phil_id:
                fork['clean'] = True
                # Fork stays with current owner until requested

    def pickup_forks(self, i: int) -> None:
        left = i
        right = (i + 1) % self.n

        # Request forks (simplified - in reality async)
        while not self.request_fork(i, left):
            time.sleep(0.01)
        while not self.request_fork(i, right):
            time.sleep(0.01)

    def putdown_forks(self, i: int) -> None:
        left = i
        right = (i + 1) % self.n
        self.release_fork(i, left)
        self.release_fork(i, right)

    def philosopher_routine(self, i: int) -> None:
        while self.running:
            self.philosophers[i].state = PhilosopherState.THINKING
            time.sleep(random.uniform(0.1, 0.5))

            self.philosophers[i].state = PhilosopherState.HUNGRY
            self.pickup_forks(i)

            self.philosophers[i].state = PhilosopherState.EATING
            self.philosophers[i].meals_eaten += 1
            time.sleep(random.uniform(0.05, 0.2))

            self.putdown_forks(i)


class DiningPhilosophersMonitor:
    """
    Solution: Monitor/Condition Variables (Dijkstra's original)
    Uses condition variables to track fork availability.
    """

    def __init__(self, n: int = 5):
        self.n = n
        self.forks = [threading.Lock() for _ in range(n)]
        self.state = [PhilosopherState.THINKING] * n
        self.condition = threading.Condition()
        self.philosophers = [Philosopher(i) for i in range(n)]
        self.running = False

    def test(self, i: int) -> bool:
        """Check if philosopher i can eat."""
        left = (i - 1) % self.n
        right = (i + 1) % self.n
        return (self.state[i] == PhilosopherState.HUNGRY and
                self.state[left] != PhilosopherState.EATING and
                self.state[right] != PhilosopherState.EATING)

    def pickup_forks(self, i: int) -> None:
        with self.condition:
            self.state[i] = PhilosopherState.HUNGRY
            while not self.test(i):
                self.condition.wait()
            self.state[i] = PhilosopherState.EATING

    def putdown_forks(self, i: int) -> None:
        with self.condition:
            self.state[i] = PhilosopherState.THINKING
            # Notify neighbors
            left = (i - 1) % self.n
            right = (i + 1) % self.n
            if self.test(left):
                self.condition.notify()
            if self.test(right):
                self.condition.notify()

    def philosopher_routine(self, i: int) -> None:
        while self.running:
            self.philosophers[i].state = PhilosopherState.THINKING
            time.sleep(random.uniform(0.1, 0.5))

            self.pickup_forks(i)

            self.philosophers[i].meals_eaten += 1
            time.sleep(random.uniform(0.05, 0.2))

            self.putdown_forks(i)


def run_simulation(solution_class, name: str, n: int = 5, duration: float = 2.0):
    """Run a dining philosophers simulation."""
    print(f"\n--- {name} ---")

    dp = solution_class(n)
    dp.running = True

    threads = [threading.Thread(target=dp.philosopher_routine, args=(i,)) for i in range(n)]

    for t in threads:
        t.start()

    time.sleep(duration)

    dp.running = False
    for t in threads:
        t.join(timeout=1.0)

    meals = [p.meals_eaten for p in dp.philosophers]
    print(f"Meals eaten: {meals} (total: {sum(meals)})")
    print(f"Distribution: {max(meals) - min(meals)} diff")


def demo_deadlock():
    """Demonstrate deadlock with naive solution."""
    print("\n--- Naive Solution (Deadlock Demo) ---")
    print("Running for 3 seconds (may deadlock)...")

    dp = DiningPhilosophersNaive(5)
    dp.running = True

    threads = [threading.Thread(target=dp.philosopher_routine, args=(i,)) for i in range(5)]

    for t in threads:
        t.daemon = True
        t.start()

    time.sleep(3)
    dp.running = False

    meals = [p.meals_eaten for p in dp.philosophers]
    print(f"Meals: {meals}")
    if sum(meals) < 10:
        print("Deadlock likely occurred!")


def demo_all_solutions():
    """Compare all deadlock-free solutions."""
    solutions = [
        (DiningPhilosophersResourceHierarchy, "Resource Hierarchy"),
        (DiningPhilosophersWaiter, "Waiter/Arbitrator"),
        (DiningPhilosophersMonitor, "Monitor/Condition Variables"),
    ]

    for cls, name in solutions:
        run_simulation(cls, name, duration=1.5)


def demo_fairness():
    """Test fairness of different solutions."""
    print("\n--- Fairness Test ---")

    def test_fairness(solution_class, name: str, n: int = 5):
        dp = solution_class(n)
        dp.running = True

        threads = [threading.Thread(target=dp.philosopher_routine, args=(i,)) for i in range(n)]
        for t in threads:
            t.start()

        time.sleep(2)
        dp.running = False
        for t in threads:
            t.join(timeout=1.0)

        meals = [p.meals_eaten for p in dp.philosophers]
        diff = max(meals) - min(meals)
        print(f"  {name}: meals={meals}, max-min diff={diff}")

    test_fairness(DiningPhilosophersResourceHierarchy, "Resource Hierarchy")
    test_fairness(DiningPhilosophersWaiter, "Waiter")
    test_fairness(DiningPhilosophersMonitor, "Monitor")


def demo_dining_savages():
    """
    Variant: Dining Savages
    Savages share a pot of food. When empty, they wake the cook.
    """
    print("\n--- Dining Savages (Variant) ---")

    class DiningSavages:
        def __init__(self, num_savages: int = 5, pot_capacity: int = 10):
            self.pot = pot_capacity
            self.pot_capacity = pot_capacity
            self.num_savages = num_savages
            self.pot_lock = threading.Lock()
            self.pot_empty = threading.Condition(self.pot_lock)
            self.pot_full = threading.Condition(self.pot_lock)
            self.meals = [0] * num_savages
            self.running = False

        def get_serving(self, savage_id: int) -> None:
            with self.pot_lock:
                while self.pot == 0:
                    # Wake cook
                    self.pot_full.notify()
                    # Wait for food
                    self.pot_empty.wait()

                self.pot -= 1
                self.meals[savage_id] += 1

        def cook(self) -> None:
            with self.pot_lock:
                while self.running:
                    while self.pot > 0:
                        self.pot_full.wait()
                    if not self.running:
                        break
                    print(f"  Cook: refilling pot ({self.pot_capacity} servings)")
                    self.pot = self.pot_capacity
                    self.pot_empty.notify_all()

        def savage_routine(self, savage_id: int) -> None:
            while self.running:
                self.get_serving(savage_id)
                time.sleep(random.uniform(0.1, 0.3))

        def run(self, duration: float = 2.0):
            self.running = True
            threads = [
                threading.Thread(target=self.savage_routine, args=(i,))
                for i in range(self.num_savages)
            ]
            cook_thread = threading.Thread(target=self.cook)

            for t in threads + [cook_thread]:
                t.start()

            time.sleep(duration)
            self.running = False

            for t in threads + [cook_thread]:
                t.join(timeout=1.0)

            print(f"Meals per savage: {self.meals}")

    ds = DiningSavages(num_savages=5, pot_capacity=5)
    ds.run(2.0)


def main():
    print("=" * 60)
    print("DINING PHILOSOPHERS PROBLEM")
    print("=" * 60)

    demo_deadlock()
    demo_all_solutions()
    demo_fairness()
    demo_dining_savages()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try dining philosophers (or press Enter to skip):")
    try:
        n = input("Number of philosophers (default 5): ").strip()
        n = int(n) if n else 5

        print("Select solution:")
        print("  1. Resource Hierarchy")
        print("  2. Waiter")
        print("  3. Monitor")
        choice = input("Choice (1-3): ").strip()

        classes = {
            '1': DiningPhilosophersResourceHierarchy,
            '2': DiningPhilosophersWaiter,
            '3': DiningPhilosophersMonitor,
        }

        cls = classes.get(choice, DiningPhilosophersResourceHierarchy)
        dp = cls(n)
        dp.running = True

        threads = [threading.Thread(target=dp.philosopher_routine, args=(i,)) for i in range(n)]
        for t in threads:
            t.start()

        print("Running... press Enter to stop")
        input()

        dp.running = False
        for t in threads:
            t.join(timeout=1.0)

        meals = [p.meals_eaten for p in dp.philosophers]
        print(f"Final meals: {meals}")

    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()