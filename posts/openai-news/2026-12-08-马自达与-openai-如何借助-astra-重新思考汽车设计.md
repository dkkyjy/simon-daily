# 马自达与 OpenAI 如何借助 Astra 重新思考汽车设计

**Date:** 2026-12-08 00:00 UTC
**Link:** https://openai.com/zh-Hans-CN/index/mazda-openai-automotive-design-astra/

---

Mazda and OpenAI explore AI agents for automotive design, using simulations to test crash components, improve aerodynamics, and inform future research."

Blue-and-orange gradient with the headline “How Mazda and OpenAI are rethinking automotive design with Astra.

This offering is not approved or endorsed by OpenCFD Limited, producer and distributor of the OpenFOAM software via www.

OPENFOAM® and OpenCFD® trade marks. OPENFOAM® is a registered trade mark of OpenCFD Limited, producer and distributor of the OpenFOAM software via www.

Mazda materials in this article are used with the consent of Mazda Motor Corporation.

Any republication of these materials elsewhere or use for other purposes is strictly prohibited."

AI in physical engineering. We’re now working with partners to apply these capabilities to real-world problems.

Today, we’re sharing what we’ve learned from our collaboration with Mazda."

Mazda’s aerodynamics and crash safety teams to understand their engineering challenges and explore how AI could work within their existing tools, workflows, and design constraints."

With Mazda’s crash safety team, we set out to design a crash can, a component that sits behind the bumper and crumples to absorb energy during a collision.

We started with a simple rectangular blank and asked Astra to find a shape that would absorb as much energy as possible while keeping the peak force it transmits to the rest of the vehicle below a specified limit."

We first incorporated Mazda’s design and simulation guidelines into Codex skills.

Astra then used those skills to autonomously explore different crash can shapes in Siemens NX, prepare them for simulation using HyperMesh to divide the digital models into smaller elements (a process called meshing), and run complex crash simulations.

By analyzing how the part folded during the simulation, Astra could decide where and how to change the three-dimensional shape of the crash can for the next iteration.

After dozens of iterations, Astra found a design that, in simulation, absorbed nearly twice as much energy as the rectangular blank while weighing less and transmitting the same peak force."

Crash safety simulation showing a crash can and a grey vehicle approaching a barrier."

Astra autonomously designs and meshes a crash can, then simulates an impact.

It analyzes how the part crumples and uses what it learns to iterate on the design to absorb more energy."

We applied a similar approach with Mazda’s aerodynamics team to reduce vehicle drag.

As air flows up and over the nose of the car, it can pull away from the surface, leading to turbulence, energy loss, and ultimately increased drag on the vehicle."

We worked with Astra to explore face upper shapes that would help the airflow stay attached to the surface.

Astra autonomously reshaped the panel, ran OpenFOAM simulations of the front of the car, and analyzed the airflow to guide the next iteration.

In about 24 hours, it tested dozens of designs and found one with a 12.

Along the way, Astra generated visualizations and reports to help engineers and designers understand why some shapes performed better than others."

Does it have to look like that?’ Our designers often ask us when we find a shape that improves airflow.

By exploring and simulating dozens of variations, Astra in Codex helps us understand which features matter for aerodynamics and where designers have room to explore.

That’s why the value of Astra and collaborating with OpenAI goes beyond task automation and shortening development cycles: it is helping us bring together Mazda’s distinctive design and aerodynamic performance without treating either as a compromise.

Mazda then used STAR-CCM+ to run higher-fidelity simulations of how air flowed around the entire car over time.

The improvement at the nose held up, but, unexpectedly, total drag on the vehicle increased.

Mazda’s engineers’ analysis explained why: the airflow off the nose retained more energy and was redirected around the sides of the car and eventually curled around the rear of the vehicle, disrupting the wake behind the car.

This led to added drag at the rear, which outweighed the gains at the front.

This finding prompted us to explore whole-vehicle optimization using AI agents working as a team."

Simulation of the vehicle’s front fascia and upper panel used to study aerodynamics."

Astra reshapes the panel between the grille and the hood to help reduce airflow separation, a major contributor to drag, at the nose.

After each simulation, Astra analyzes where the airflow loses energy to decide what to change next."

The challenges we explored with Mazda share a common underlying structure.

The goal is to find a design that performs better in simulation while meeting engineering constraints.

For the nose panel, this meant reducing the local pressure deficit while keeping the mounting points fixed and limiting how far the panel could extend."

Optimizing an entire vehicle requires evaluating how dozens of components interact, not just how they perform individually.

This makes it an ideal problem for teams of AI agents, who can work to explore design possibilities in parallel while coordinating to account for their interactions."

Agent teams explore vehicle designs, simulate airflow, and share results through a common memory board."

Diagram of agent teams exploring vehicle designs, simulating airflow, and sharing results through a common memory board."

We applied this approach to optimizing the aerodynamics of a 2017 Mazda CX-5 by assembling four teams of four agents, each powered by an internal OpenAI model and all working toward reducing total vehicle drag.

Each team developed its own design, with a lead agent coordinating three agents exploring different regions of the car."

Modify geometry, explore alternative shapes, and build on promising designs from their own or other teams."

Run simulations to estimate overall vehicle drag, check design constraints, and compare results against previous designs."

Communicate designs, results, and observations through a shared message board, enabling teams to build on one another’s discoveries."

When one team shared a design extending the rear spoiler and reshaping the rear corners, another team reproduced those changes and combined them with its own nose and wheel modifications.

The agents then tested an alternative spoiler shape, compared results, and selected the more promising design for a longer OpenFOAM simulation, which estimated 9.

As agents explored more designs in parallel, simulation time increasingly became the bottleneck.

This led us to explore evaluating more candidates efficiently while still grounding the optimization in accurate physics simulations."

Four agent teams compare aerodynamic simulations of a red Mazda CX-5."

Teams of AI agents work together to explore aerodynamics changes to a Mazda CX-5.

One team finds a favorable rear spoiler and corner change, and communicates it to other teams on a shared message board.

Another team then combines it with a nose and configuration it was working on."

Teams of AI agents work together to explore aerodynamic changes to a Mazda CX-5.

Another team then combines it with a nose and wheel configuration it was working on."

With AI-powered engineering, generating new designs becomes faster and less costly, and the bottleneck shifts to evaluating those designs through high-fidelity physics simulations.

These can take days or weeks per design. To address this, we explored whether AI agents can predict how designs will perform based on past simulation data."

CFD simulations of 500 geometrically varied versions of the DrivAer reference car.

Given a test car’s shape, Astra predicted pressure and wall shear stress (friction from airflow) across its surface, without access to the dataset’s training examples."

Given simulation data from a set of training cars, Astra built a surrogate, a model that approximates simulation results, to predict pressure and wall shear stress on the test cars."

Its average error in predicting vehicle drag fell from 5.

Comparison of aerodynamic predictions: mean drag error is 5.

Astra can predict the flow fields around vehicles directly and it can leverage past simulation data to build state of the art surrogate models."

Astra can predict the flow fields around vehicles directly, and it can leverage past simulation data to build state-of-the-art surrogate models."

Using the predictive model it built, Astra explored over 1,200 design trials in four hours of active search and found a design with a predicted 8% reduction in whole-vehicle drag relative to the baseline."

Animation of predicted drag reduction during surrogate-powered design search, alongside the best vehicle design and its edited areas."

With access to a trained surrogate, Astra can rapidly optimize car geometry without being bottlenecked by simulation times.

The accuracy and domain of validity of the surrogate become the bottleneck."

Faster predictive models allow agents to explore thousands of designs, but optimizing against an approximation introduces a new challenge: agents may find designs that exploit the surrogate’s errors rather than improve real aerodynamic performance.

A key research direction is teaching agents when to trust approximate predictions, when to invest in high-fidelity simulations, and how to use both to efficiently discover better physical designs."

Our work with Mazda raised a broader question: Can models use simulations to improve designs across other engineering domains?

To explore this, we created simulation optimization tasks spanning fluid dynamics, structural mechanics, and robotics, and added them as training tasks for an internal model."

We evaluated performance on a set of tasks the model had not seen during training, such as reducing drag on a car, designing a bicycle frame that withstands different loads, and building a robotic hand that can manipulate objects.

The model outputs were graded with simulation tools on how well they met the task’s functional objectives.

When given more time to reason, the internal model’s average performance rose from 0.

Astra’s stayed between 0.21 and 0.25. We see this as unlocking exciting frontier capabilities for our next generation of models."

Each dot represents one model at one compute setting.

The 3 runs are averaged within each task, then the 26 task means are averaged.

Error bars show ±1 standard error: the sample standard deviation of the 26 task means divided by the square root of 26.

X positions already include log scaling and are plotted on a linear 0–1 axis with ticks and numeric tick labels hidden."

Our work with Mazda offers a glimpse into how AI could transform physical engineering.

With Astra carrying out design, meshing, simulation, and optimization, engineers can spend more time creatively exploring new designs, investigating the physics behind them, and introducing new constraints as they discover what works."

As our models improve, we’re excited to continue working alongside Mazda and other engineering partners to tackle increasingly ambitious problems.

These collaborations help us understand where our models fall short on real engineering tasks and turn those challenges into research that improves the next generation of models."

At Mazda, we’re always looking for ways to build better cars for our customers, testing even the smallest changes to a part’s shape to improve performance.

Even a single component has countless design possibilities, and when you put all those components together into a car, there are far more combinations than we could ever test.

Working with AI agents can open up a much wider range of designs for us to explore and ultimately help us deliver cars with a level of performance we couldn’t have achieved before.

Deployment gap illustration with a blue curve and labeled gap."

Abstract blue wallpaper with soft green and yellow accents."

Clean abstract blue and yellow art card for “Introducing the Admin plugin for ChatGPT Work and Codex.
