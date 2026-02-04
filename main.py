from PIL import Image

import trackio


def main():
    run = trackio.init(
        project="trackio-repro",
        name="test-run",
    )

    img = Image.open("sample.png")
    trackio.log({"sample_image": trackio.Image(img, caption="Sample image")}, step=0)

    trackio.finish()
    print(f"Logged image to run: {run.name}")


if __name__ == "__main__":
    main()
