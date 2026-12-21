---
title: Research
nav:
  order: 1
  tooltip: What we work on
---

# {% include icon.html icon="fa-solid fa-microscope" %}Overview

The research interests of the group are broadly centred on protein dynamics and drug design but with a particular interest in membrane proteins. We use and develop a variety of computational tools to improve our understanding of how ligand-binding controls conformational change in proteins. A better understanding of this should enable more rational design of drugs and treatments. Thus much of our work is in collaboration with pharmaceutical companies. We have good local computational resources, but we also make extensive use of ARCHER2 via the  <a href="https://www.hecbiosim.org">HECBioSim</a> Consortium. We are also founder members of the  <a href="https://www.ccpbiosim.org">CCPBioSim</a> - a collaborative computational project for Biomolecular simulation. The following sections provide a little more detail on the areas of current research.

{% include section.html %}

## Transporters and related proteins

One of the main current interests of the lab is trying to understand exactly how transport processes are coupled to energy gradients, in particular to proton gradients. We have mapped out many of the individual free energy pathways for PepT2 transporter [1] and more recently we have kinetic rates for all the key transitions that likely exist in the proton-coupled cystinosin transporter.   This latter work demonstrated that in fact coupling in this case may simply be a macroscopic observation that arises from competing fluxes rather than the transport process being geniunely coupled [2]. 

{% include section.html %}

## Synaptic receptors

We have had a long-standing interest in developing and applying computational methods, including docking and molecular dynamics simulations, to receptor proteins and especially ligand-gated ion channels, such as the glutamate receptor or the glycine receptor.  In the case of the glycine receptor we were able to predict the binding mode of glycine [1] before it was confirmed by X-ray crystallography.

<img src="../images/research/glycine-for-web.png" alt="Glycine">

Overlay of our predicted binding mode of glycine (Yu et al. Biochemistry 2014, 53:6041-6051) with X-ray structure (Huang et al. Nature Str. & Mol. Biol., 2016, 24:277-280) solved later.

We were able to resolve a long-standing question in ligand-gated ion channel biology - what does the open state of the glycine receptor look like? Despite its simplicity, it is a non-trivial question to address, because even static structures that might appear to be open from a geometric point of view, the physical environment may still be such that ions and water cannot flow through the gap and thus the channel may still in fact be closed. Furthermore, the open state of such channels is only meta-stable and difficult to study by structural biology techniques. Simulation is an ideal and complementary tool in this case. Through patient and careful molecular dynamics studies we were able to show how the highly conserved leucine residue (at the 9' postion) that is known to act as the main gating point in resting state can adopt a rotameric conformation whereby it swings into its own "mini binding pocket" leading to a pore that is stable and water/ion permeable [2]. This observation has since been confirmed by more recently cryo-EM studies of not only the glycine receptor but other members of the so-called cys-loop receptor family. You can see a movie showing a top-down (ie from the synapse) view of the pore and how these leucines site in perfectly suited "mini binding pockets"

{% include section.html %}

## Drug design

Methods for predicting and classifying water molecules in binding sites, understanding the limits of scoring functions in virtual screening, and absolute binding free-energy calculations for affinity and selectivity.

{%
  include button.html
  link="publications"
  text="See our publications"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}
