# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = [
#     "marimo>=0.23.16,<0.24",
#     "chemplot==1.2.0",
#     "rdkit>=2024.9.6",
#     "numpy<2",
#     "bokeh>=2.4,<3",
#     "setuptools<81",
# ]
# ///

import marimo

__generated_with = "0.23.16"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import matplotlib.pyplot as plt
    from chemplot import Plotter, load_data
    return mo, plt, Plotter, load_data


@app.cell
def _(mo):
    mo.md("""
    # ECFP4 chemical space with ChemPlot

    Demonstration using ChemPlot's bundled BBBP dataset (blood-brain barrier
    permeability labels, not natural-product classes). A reproducible sample
    of 300 records is used.

    ChemPlot **1.2.0** is pinned because its structural mode uses RDKit Morgan
    fingerprints (radius 2, 2048 bits). Later releases use a path fingerprint
    instead. No custom fingerprint or dimensionality-reduction algorithm is
    implemented here.

    [ChemPlot source (1.2.0)](https://github.com/mcsorkun/ChemPlot/blob/1.2.0/chemplot/descriptors.py) ·
    [ChemPlot documentation](https://chemplot.readthedocs.io/en/latest/user_manual/similarity.html)
    """)
    return


@app.cell
def _(load_data, mo):
    data = load_data("BBBP").sample(n=300, random_state=42).reset_index(drop=True)
    mo.ui.table(data)
    return (data,)


@app.cell
def _(Plotter, data, plt):
    cp_pca = Plotter.from_smiles(
        data["smiles"].tolist(),
        target=data["target"].tolist(),
        target_type="C",
        sim_type="structural",
    )
    pca_coordinates = cp_pca.pca(random_state=42)
    pca_ax = cp_pca.visualize_plot(title="ECFP4 | PCA")
    pca_figure = pca_ax.figure
    plt.close(pca_figure)
    pca_figure
    return (pca_coordinates,)


@app.cell
def _(Plotter, data, plt):
    cp_umap = Plotter.from_smiles(
        data["smiles"].tolist(),
        target=data["target"].tolist(),
        target_type="C",
        sim_type="structural",
    )
    umap_coordinates = cp_umap.umap(
        n_neighbors=15, min_dist=0.1, pca=False, metric="jaccard", random_state=42
    )
    umap_ax = cp_umap.visualize_plot(title="ECFP4 | UMAP (Jaccard)")
    umap_figure = umap_ax.figure
    plt.close(umap_figure)
    umap_figure
    return (umap_coordinates,)


@app.cell
def _(mo, pca_coordinates, umap_coordinates):
    mo.vstack([
        mo.md("## PCA coordinates"),
        mo.ui.table(pca_coordinates),
        mo.md("## UMAP coordinates"),
        mo.ui.table(umap_coordinates),
    ])
    return


if __name__ == "__main__":
    app.run()
