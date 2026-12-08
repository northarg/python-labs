"""Генерация несущей и модулирующего сигнала."""

import numpy as np


class SignalGenerator:
    def __init__(self, sample_rate=10_000, duration=1):
        if sample_rate <= 0 or duration <= 0:
            raise ValueError("Частота дискретизации и длительность должны быть положительными")
        self.sample_rate = sample_rate
        self.time = np.arange(round(sample_rate * duration)) / sample_rate

    def sine(self, frequency, amplitude=1):
        if not 0 <= frequency < self.sample_rate / 2:
            raise ValueError("Частота должна быть ниже частоты Найквиста")
        return amplitude * np.sin(2 * np.pi * frequency * self.time)


class Modulator:
    def __init__(self, generator, carrier_frequency):
        generator.sine(carrier_frequency)
        self.generator = generator
        self.carrier_frequency = carrier_frequency

    def am(self, message, depth=0.6):
        return (1 + depth * message) * self.generator.sine(self.carrier_frequency)

    def fm(self, message, deviation=30):
        time = self.generator.time
        integral = (np.cumsum(message) - message) / self.generator.sample_rate
        return np.sin(2 * np.pi * (self.carrier_frequency * time + deviation * integral))

    def pm(self, message, sensitivity=1):
        return np.sin(
            2 * np.pi * self.carrier_frequency * self.generator.time + sensitivity * message
        )
