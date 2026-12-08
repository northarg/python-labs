"""Построение и сохранение осциллограмм."""

import matplotlib.pyplot as plt


class Visualizer:
    def plot(self, time, signals):
        figure, axes = plt.subplots(len(signals), 1, sharex=True, squeeze=False)
        for axis, (label, values) in zip(axes[:, 0], signals.items()):
            axis.plot(time, values, linewidth=0.9)
            axis.set_ylabel(label)
            axis.grid(alpha=0.25)
        axes[-1, 0].set_xlabel("Время, с")
        figure.tight_layout()
        return figure

    def save(self, figure, path):
        figure.savefig(path, dpi=160)
        plt.close(figure)
