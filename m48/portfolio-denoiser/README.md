# Digit Denoiser

Clean up noisy handwritten digits with a denoising autoencoder (Module 48), and look at the latent space it learns.

## Files

- `logic.py`: the code you submit. Keep the function names.
- Data: scikit-learn's bundled 8x8 digits (`sklearn.datasets.load_digits`), so nothing to download.

## Steps

1. Run the starter: it projects onto 8 principal components (a linear autoencoder) and only removes some noise.
2. Rewrite `fit` to train a denoising autoencoder: noisy copies in, clean digits out, through a narrow middle.
   `sklearn.neural_network.MLPRegressor` with three hidden layers (wide, narrow, wide) is enough.
3. Make `encode` return the narrow middle layer (32 numbers or fewer).
4. Plot the codes in 2-D (PCA or t-SNE, Module 36) coloured by digit, and show a few before and after images.

The grader needs the cleaned images' error to be at most 55% of the noisy images' on digits it never trained on.
Plain PCA gets about 60%.

## Run it

```bash
pip install numpy scikit-learn
python logic.py
```

## Make it portfolio-ready

Add a README with a grid of noisy, cleaned and original digits, your latent-space plot, and a results table for
PCA versus your autoencoder at a few noise levels.
