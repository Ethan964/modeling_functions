import matplotlib.pyplot

# want a mutable, dynamic plotting function that allows user to customize plot without needing to know the ins and outs of matplotlib/seaborn


# need to be able to handle all types of plt plots

# these include:

# plot, scatter, bar, imshow, contour, pie, boxplot, hist, 


class plot():
    def __init__(self, type, data, subplots=False):
        self.type = type
        self.data = data
        
    def plot_intake(type, data):
        type = str(input('Input type of plot desired: '))

    def plot_config():
        