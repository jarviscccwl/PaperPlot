"""论文绘图的 Matplotlib 样式。"""

from contextlib import contextmanager

import matplotlib as mpl


PALETTES = {
    "缤纷夏日": ("#33ABC1", "#FCC41E", "#81B21F", "#F59B7B", "#8D73BA"),
    "经典蓝橙": ("#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7"),
    "海岸蓝绿": ("#163A5E", "#3572A5", "#14858C", "#56A9B7", "#8CC7AF"),
}
ERRORBAR = dict(elinewidth=0.65, capsize=2.2, capthick=0.55)


@contextmanager
def style(palette="缤纷夏日"):
    colors = PALETTES[palette]
    with mpl.rc_context({
        "axes.prop_cycle": mpl.cycler(color=colors),
        "font.family": ["STIXGeneral", "SimSun"],
        "mathtext.fontset": "stix",
        "font.size": 11,
        "text.color": "#25292D",
        "figure.titlesize": 14,
        "figure.titleweight": "bold",
        "figure.labelsize": 12,
        "figure.constrained_layout.use": True,
        "figure.constrained_layout.w_pad": 0.08,
        "figure.constrained_layout.h_pad": 0.06,
        "figure.constrained_layout.wspace": 0.05,
        "figure.constrained_layout.hspace": 0.04,
        "axes.titlesize": 12,
        "axes.titleweight": "normal",
        "axes.titlelocation": "left",
        "axes.labelsize": 12,
        "axes.labelcolor": "#25292D",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.7,
        "axes.edgecolor": "#697078",
        "axes.axisbelow": True,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.linewidth": 0.5,
        "grid.color": "#E2E5E9",
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "xtick.color": "#42484E",
        "ytick.color": "#42484E",
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "xtick.major.width": 0.65,
        "ytick.major.width": 0.65,
        "legend.fontsize": 11,
        "legend.frameon": False,
        "legend.handlelength": 2.4,
        "legend.handletextpad": 0.55,
        "legend.columnspacing": 1.5,
        "lines.linestyle": "-",
        "lines.linewidth": 1.1,
        "lines.markersize": 3.6,
        "lines.markerfacecolor": "auto",
        "lines.markeredgecolor": "#6D7380",
        "lines.markeredgewidth": 0.35,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.dpi": 300,
        "savefig.format": "png",
    }):
        yield colors


def title(fig, text):
    return fig.suptitle(text, fontfamily=["STIXGeneral", "SimHei"])
