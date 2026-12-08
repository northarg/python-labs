"""Демонстрация симулятора радиоканала."""

from .noise import add_noise
from .signals import Modulator, SignalGenerator
from .visualization import Visualizer


def main():
    generator = SignalGenerator(duration=0.2)
    modulator = Modulator(generator, carrier_frequency=160)
    message = generator.sine(10)
    am = modulator.am(message)
    signals = {
        "Сообщение": message,
        "AM": am,
        "FM": modulator.fm(message),
        "PM": modulator.pm(message),
        "AM + шум": add_noise(am, seed=42),
    }
    visualizer = Visualizer()
    visualizer.save(visualizer.plot(generator.time, signals), "radio.png")


if __name__ == "__main__":
    main()
