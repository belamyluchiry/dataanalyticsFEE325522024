import sys
import matplotlib.pyplot as plt
from matplotlib.widgets import Button #to enable user interaction

def main():
    # Ghana Data
    ghana_years = [2015, 2016, 2017, 2018, 2019]
    ghana_area = [1562363, 1598712, 1642390, 1675421, 1720041]
    ghana_yield = [457.2, 460.1, 470.5, 465.3, 472.8]
    ghana_prod = [714000, 735000, 770000, 780000, 812000]

    """
    # Ivory Coast Data
    """
    ivc_years = [2015, 2016, 2017, 2018, 2019]
    ivc_area = [3458163, 3168749, 3982695, 4072832, 4308544]
    ivc_yield = [519.4, 515.7, 510.7, 518.9, 518.7]
    ivc_prod = [1794000, 1633000, 2034000, 2114000, 2233000]

    def plot_ghana_yield(ax):
        ax.scatter(ghana_years, ghana_yield, color="maroon")
        ax.set_title("Ghana Cocoa Yield Over Years")
        ax.set_xlabel("Year")
        ax.set_ylabel("Yield (kg/ha)")
        ax.grid(True)
        ax.set_xticks(ghana_years)  # force integer years

    def plot_ivc_yield(ax):
        ax.scatter(ivc_years, ivc_yield, color="blue")
        ax.set_title("Ivory Coast Cocoa Yield Over Years")
        ax.set_xlabel("Year")
        ax.set_ylabel("Yield (kg/ha)")
        ax.grid(True)
        ax.set_xticks(ivc_years)

    def plot_ghana_area(ax):
        ax.bar(ghana_years, ghana_area, color="maroon")
        ax.set_title("Ghana Cocoa Area Harvested Over Years")
        ax.set_xlabel("Year")
        ax.set_ylabel("Area harvested (ha)")
        ax.tick_params(axis="x", rotation=45)
        ax.set_xticks(ghana_years)

    def plot_ivc_area(ax):
        ax.bar(ivc_years, ivc_area, color="blue")
        ax.set_title("Ivory Coast Cocoa Area Harvested Over Years")
        ax.set_xlabel("Year")
        ax.set_ylabel("Area harvested (ha)")
        ax.tick_params(axis="x", rotation=45)
        ax.set_xticks(ivc_years)

    plots = [plot_ghana_yield, plot_ivc_yield, plot_ghana_area, plot_ivc_area]

    # navigation for user
    class PlotNavigator:
        def __init__(self, plots):
            self.plots = plots
            self.index = 0
            self.fig, self.ax = plt.subplots(figsize=(7, 5))
            plt.subplots_adjust(bottom=0.2)

            self.update_plot()

            ax_next = plt.axes([0.8, 0.05, 0.15, 0.075])
            self.btn_next = Button(ax_next, "Next", color="green", hovercolor="green")
            self.btn_next.on_clicked(self.next_plot)

        def update_plot(self):
            self.ax.clear()
            self.plots[self.index](self.ax)
            self.fig.canvas.draw_idle()

        def next_plot(self, event):
            self.index = (self.index + 1) % len(self.plots)  # cycle
            self.update_plot()

    navigator = PlotNavigator(plots)
    plt.show()

if __name__=='__main__':
    sys.exit(main())
