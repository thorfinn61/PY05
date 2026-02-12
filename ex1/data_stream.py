from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


# Configuration des couleurs ANSI
BLUE, GREEN, YELLOW, CYAN, RESET = (
    "\033[94m", "\033[92m", "\033[93m", "\033[96m", "\033[0m"
)


class DataStream(ABC):
    def __init__(self, stream_id: str):
        self.stream_id = stream_id
        self.processed_count = 0

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        """Méthode abstraite pour traiter un lot de données."""
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Implémentation par défaut : filtre par critère textuel."""
        if not criteria:
            return data_batch
        return [
            item for item in data_batch
            if str(criteria).lower() in str(item).lower()
        ]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Retourne les statistiques de base du flux."""
        return {
            "stream_id": self.stream_id,
            "total_processed": self.processed_count
        }


class SensorStream(DataStream):
    def process_batch(self, data_batch: List[Any]) -> str:
        readings = [d for d in data_batch if isinstance(d, (int, float))]
        self.processed_count += len(readings)
        avg = sum(readings) / len(readings) if readings else 0
        return (f"Sensor analysis: {len(readings)} readings processed, "
                f"avg temp: {avg:.2f}°C")


class TransactionStream(DataStream):
    def process_batch(self, data_batch: List[Any]) -> str:
        flows = [d for d in data_batch if isinstance(d, (int, float))]
        self.processed_count += len(flows)
        net_flow = sum(flows)
        return (f"Transaction analysis: {len(flows)} operations, "
                f"net flow: {net_flow:+} units")


class EventStream(DataStream):
    def process_batch(self, data_batch: List[Any]) -> str:
        events = [str(d) for d in data_batch]
        self.processed_count += len(events)
        errors = [e for e in events if "error" in e.lower()]
        return (f"Event analysis: {len(events)} events, "
                f"{len(errors)} error(s) detected")


class StreamProcessor:
    def __init__(self):
        self.streams: List[DataStream] = []

    def add_stream(self, stream: DataStream):
        self.streams.append(stream)

    def process_all(self, batches: List[List[Any]]):
        print(f"{YELLOW}=== Polymorphic Stream Processing ==={RESET}")
        print("Processing mixed stream types through unified interface...")

        for i, (stream, batch) in enumerate(zip(self.streams, batches)):
            try:
                result = stream.process_batch(batch)
                print(f"{BLUE}Batch {i+1} Results:{RESET}\n- {result}")
            except Exception as e:
                print(f"\033[91mError stream {stream.stream_id}: {e}{RESET}")


def main():
    print(f"{CYAN}=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ==={RESET}")

    sensor = SensorStream("SENSOR_001")
    trade = TransactionStream("TRANS_001")
    event = EventStream("EVENT_001")

    print(f"{BLUE}Initializing Sensor Stream...{RESET}")
    print(f"Stream ID: {sensor.stream_id}, Type: Environmental Data")
    print(sensor.process_batch([22.5, 65, 1013]))

    print(f"\n{BLUE}Initializing Transaction Stream...{RESET}")
    print(f"Stream ID: {trade.stream_id}, Type: Financial Data")
    print(trade.process_batch([100, -150, 75]))

    print(f"\n{BLUE}Initializing Event Stream...{RESET}")
    print(f"Stream ID: {event.stream_id}, Type: System Events")
    print(event.process_batch(["login", "error", "logout"]))

    manager = StreamProcessor()
    manager.add_stream(sensor)
    manager.add_stream(trade)
    manager.add_stream(event)

    mixed_batches = [
        [20.1, 24.8],
        [500, -200, 100, -50],
        ["login", "upload", "error"]
    ]

    print("")
    manager.process_all(mixed_batches)

    print(f"\n{YELLOW}Stream filtering active: High-priority data only{RESET}")
    crit = event.filter_data(["login", "ERROR: DB Down"], criteria="ERROR")
    print(f"Filtered results: {len(crit)} critical events found.")

    print(f"\n{GREEN}All streams processed successfully.{RESET}")


if __name__ == "__main__":
    main()
