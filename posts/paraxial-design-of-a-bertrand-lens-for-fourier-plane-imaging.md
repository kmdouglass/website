<!--
.. title: Paraxial Design of a Bertrand Lens for Fourier Plane Imaging
.. slug: paraxial-design-of-a-bertrand-lens-for-fourier-plane-imaging
.. date: 2026-12-18 16:10:37 UTC+01:00
.. tags: microscopy, lens design
.. category: optics
.. link: 
.. description: I discuss the paraxial design of a Bertrand lens for Fourier plane imaging.
.. type: text
.. has_math: true
-->

Recent work in the lab has required me to perform quantitative imaging of the back focal plane (BFP) of a microscope objective. Traditionally, one uses a [Bertrand lens](https://en.wikipedia.org/wiki/Phase_telescope) to do this. A Bertrand lens is really nothing fancy; it's just an extra lens inserted into the optical path of the microscope that forms an image of the BFP in the eyepiece or on the camera, rather than the sample. Microscopists often use one to align the annulus and phase rings for phase contrast imaging.

The microscope in question is a Zeiss Axio Observer 7. As it turns out, this task is harder than I expected for a few reasons:

1. The microscope has a built-in Bertrand lens, but it images the BFP only through the eyepiece; I need a camera for quantitative imaging
1. The only unused camera port is the phototube right behind the eyepiece binoculars
1. I have limited space to work due to a live cell incubator built around the body of the microscope
1. The exact optical path is unknown to me

Regardless, I need the measurements and decided that this would be a fun side project that should be easily accomplished in a few days of work.

# Possible Solutions to the Problem

I approached the problem by first listing a few possible solutions.

1. **Build a 4f system onto the side port.** This is probably the immediate solution that comes to mind to people working in optics labs, but in my case it's not a good one. The microscope is frequently used, so it can't be put out of commission for more than a day. I'd still need to swap in a camera between the 4f lenses to image the BFP and remove it to image the sample, and I don't really have enough space to build something big. Furthermore, I'd have to somehow make the whole setup light-tight. Overall, this approach brings along a lot of additional problems with it.
1. **Attach a smart phone camera to the eyepiece and use the built-in Bertrand lens.** This one is appealing because it seems simple. But I didn't want to design a mechanical coupler to mount the phone to the eyepiece and iterate over refinements. Anyone who has tried to use their phone to image through an eyepiece knows it can be a pain to match the eyepiece pupil to the phone's camera. Plus, I don't know whether it's possible to adjust the settings on a phone's sensor so that intensity measurements are linear over signal levels. This means I'd have to attach a spare USB camera to the assembly instead, which isn't a big deal but is still worth considering.
1. **Attach a camera to the binocular without an eyepiece.** With the eyepiece removed one can directly view the pupil by eye, and it's easier to attach a camera to the binocular head. But a sensor would still require a lens, and the image of the pupil is probably too small for quantitative imaging.
1. **Build a Bertrand lens and sensor assembly and attach it to the phototube.** This is the approach I decided upon, mostly because I can use standard optomechanics to build the assembly directly onto a port that's already intended for a camera. Plus, the vertical orientation of the phototube affords about 15 or 16 cm of depth before I hit the ceiling of the incubator.

## Back focal plane, pupil plane, or Fourier plane?

Before proceeding, I think it's a good idea to clear up some confusion between similar terms. I often see BFP and pupil used interchangeably in microscopy, but these aren't really the same thing. The BFP is the plane where parallel rays leaving the sample are brought to a focus. The pupil, on the other hand, corresponds to the objective's aperture stop. It is the aperture (or image of the aperture) that most limits the angle of the [marginal ray](https://spie.org/publications/spie-publication-resources/optipedia-free-optics-information/pm92_161_marginal_chief_rays). Now, the two are colocated **in the paraxial limit and when the objective lens is object-space telecentric;** most modern objectives are object-space telecentric by design. At high NA, which is the case for most of the imaging that I am concerned with, the pupil changes shape and position across the field, and the focal plane becomes a curved surface[^1]. So asking whether the pupil and BFP are in the same axial plane becomes a bit ambiguous.

My application is primarily about resolving the angular spectrum components emitted from the sample. For this reason and the ambiguity above, I choose the term Fourier plane to refer to the plane I wish to image for the rest of this post. It is, for practical purposes, the same as the objective's BFP.

# The Paraxial Model

The primary consideration in this design is where to put the Bertrand lens and the camera. To better understand the problem, I've made the following illustration of the paraxial design of the Fourier plane imaging system. **The illustration is not drawn to scale.**

<figure>
  <img src="/images/bertrand-lens-design.png">
</figure>

Positive lenses are drawn as vertical lines capped by arrowheads, and their focal lengths \\( f_i \\) are drawn as thin, horizontal arrows. The sample/image and Fourier conjugate planes are the dotted and dashed vertical lines, respectively. The intermediate Fourier plane is drawn in gray to denote that, in this example, it is a virtual image.

The purpose of this system is to form an image of the objective's Fourier plane on the sensor.

The distance between the objective and tube lenses is, in general, not equal to the sum of their focal lengths in a widefield microscope. This is denoted by the variable \\( z_o \\), which represents the distance between their focal points. 

As a result of this configuration, a (possibly virtual) image of the Fourier plane is formed a distance \\( z_p \\) from the tube lens image plane. The Bertrand lens then forms a real image of the Fourier plane image on the sensor a distance \\( z_p' \\) from its back focal plane.

## Intermediate Fourier Plane Location

The thin lens equation determines the location of the intermediate image of the Fourier plane, \\( z_p \\). First, let \\( s = f_{TL} + z_o \\) represent the distance of the objective's Fourier plane from the tube lens. \\( z_o \\) is negative in the illustration. Its image is formed at a distance

$$\begin{eqnarray}
s' &=& \left( \frac{1}{f_{TL}} - \frac{1}{s}\right)^{-1} \\\\
   &=& \left( \frac{1}{f_{TL}} - \frac{1}{f_{TL} + z_o}\right)^{-1}
\end{eqnarray}$$

from the tube lens. As a sanity check, the focal planes overlap when \\( z_o = 0 \\) and the image of the Fourier plane is formed at infinity.

Next, the distance (relative to the tube lens) between the intermediate sample and Fourier image planes, \\( z_p \\), is determined by the equation

$$\begin{eqnarray}
s' &=& f_{TL} + z_p \\\\
\left( \frac{1}{f_{TL}} - \frac{1}{f_{TL} + z_o}\right)^{-1} &=& f_{TL} + z_p
\end{eqnarray}$$

or

$$\begin{eqnarray}
z_p &=& \left( \frac{1}{f_{TL}} - \frac{1}{f_{TL} + z_o}\right)^{-1} - f_{TL} \\\\
    &=& f_{TL}^2 / z_o. 
\end{eqnarray}$$

so that the intermediate Fourier plane image is located at a distance \\( f_{TL}^2 / z_o \\) from the intermediate sample plane image.

## Final Fourier Plane Image Location

The location of the last Fourier plane conjugate image is determined by reapplying the thin lens equation, this time using the intermediate Fourier plane image as the object and the Bertrand lens focal length. Let \\( z_B \\) represent the distance from the focal plane of the tube lens to the focal plane of the Bertrand lens. In this sense, \\(z_B \\) is analogous to \\( z_o \\), but for the tube lens/Bertrand lens spacing. Then the object distance for the Bertrand lens is \\( f_B + z_B - z_p \\). The image location after the Bertrand lens is

$$
f_B + z_p' = \left[ \frac{1}{f_B} - \frac{1}{ f_B + z_B - z_p } \right]^{-1}.
$$

Solving for \\( z_p' \\) and substituting in the previous expression for \\( z_p \\), I find

$$
z_p' = \frac{f_B^2}{z_B - f_{TL}^2 / z_o}.
$$

## Magnification

The magnification of the Fourier plane on the sensor is the product of the intermediate magnifications.

$$
M_1 = -\frac{f_{TL} + z_p}{f_{TL} + z_o}
$$

Substitute in \\( z_p = f_{TL}^2 / z_o \\) and reduce to get

$$
M_1 = -\frac{f_{TL}}{z_o}.
$$

Similarly, the magnification of the virtual, intermediate Fourier plane image by the Bertrand lens is

$$
M_2 = -\frac{f_B}{z_B - z_p}.
$$

The total magnification after simplification is a function of both \\( z_o \\) and \\( z_B \\).

$$
M = \frac{f_{TL} f_B}{z_o z_B - f_{TL}^2}
$$

# The Paraxial Design

## Constraints

### System Length

Ok, so I have a paraxial model of the Bertrand lens assembly, including where to put the sensor and the overall magnification of the Fourier plane. But how exactly can this model help me?

First, consider that there is only about 15 or 16 cm of depth in which the assembly can fit.

<figure>
  <img width="50%" src="/images/phototube-working-depth.jpg">
</figure>

Second, I don't actually know the objective/tube lens separation distance, meaning that \\( z_o \\) is unknown.

The approach I will take is to pick focal lengths of commonly available lenses for \\( f_B \\) and estimate the assembly length over a range of plausible objective/tube lens separations.

The distance from the intermediate image plane to the sensor is

$$L = z_B + 2f_B + z_p', \qquad z_p' = \frac{f_B^2}{z_B - z_p}.$$

\\( z_B \\), the distance from the intermediate sample image plane to the front focal plane of the Bertrand lens, is assumed 0 for now. It should also determine higher order performance metrics, such as aberrations and vignetting, so I will look into varying it later.

### Image Size

Next, I'd like to know how large the Fourier plane image is so that I can select an appropriate sensor. I really like the [Raspberry Pi High Quality Camera](https://www.raspberrypi.com/products/raspberry-pi-high-quality-camera/) and will use it for this project because I keep several on hand. The chip's short side has a length of 4.71 mm, so I need the image to be less than this size.

The real diameter of the objective's Fourier plane is \\( D = 2 \text{NA} f_{TL} / M_{OBJ} \\), where \\( \text{NA} \\) is the numerical aperture and \\( M_{OBJ} \\) the magnification of the objective. I will be using a 63x, 1.4 NA objective in this project. Zeiss tube lenses have a focal length of 165 mm.

## The Results

Below is a plot of the paraxial system length vs. \\( z_p \\) for Bertrand lenses of two different focal lengths. I chose \\( z_p \\) instead of \\( z_o \\) because I don't know what relay lenses are present in the system and because \\( z_p \\) is measurable from the phototube port. (Though the measurement requires me to have already built the assembly. Chicken and egg, I suppose.) The range covers virtual images only. At \\( z_p = -165 \\) mm the objective's Fourier plane lies at the tube lens, and as \\( z_p \to -\infty \\) the objective and tube lens focal planes coincide.

<figure>
  <img src="/images/bertrand-lens-system-length.png">
</figure>

And what follows is a plot of the ratio of the Fourier plane image's diameter to the length of the short side of the chip for two different values of the Bertrand lens position. At \\( z_B = 0 \\), the magnification is a constant and not terribly interesting.

<figure>
  <img src="/images/bertrand-lens-magnification.png">
</figure>

Clearly the 50 mm lens satisfies the system length requirements and has about 3 cm to 5 cm of tolerance to accommodate real lens thicknesses, the camera, and the C-mount offset distance of 17.5 mm from the tube adapter's flange. The 75 mm lens, on the other hand, leads to assemblies that are too long. Even if I reduce \\( z_B \\), the assembly almost certainly will not fit across the full range of possible values for the objective/tube lens offset when I take into account the C-mount image plane offset and real component thicknesses.

In terms of magnification, the 75 mm lens is slightly better because it produces larger images, but the 50 mm lens still spans about half the chip's short side and leaves a lot of room for adjustments.

# Conclusion

I will go with a 50 mm Bertrand lens for this design because the 75 mm lens likely won't fit. The main uncertainty now is how this lens will perform in a real design. 50 mm is not a long focal length, so I anticipate both geometric and chromatic aberrations to be significant. I also would like to check the real system length before building the assembly to ensure it can fit within the available space.

[^1]: See Figure 2 of the excellent paper entitled "Comparative analysis of imaging configurations and objectives for Fourier microscopy" <https://doi.org/10.48550/arXiv.1507.04037>
