---
id: research-publications
title: Research & Technical Publications
sidebar_label: Research & Papers
sidebar_position: 8
---

# Peer-Reviewed Research & Technical Authoring

Alongside developer tutorials and API documentation, I have authored and structured **8 international peer-reviewed technical manuscripts** (30–44 pages each) across **5G Wireless Networks, Deep Learning, and Cybersecurity**.

These publications demonstrate my ability to collaborate with multinational engineering teams, verify complex algorithms, design system architecture diagrams, and communicate dense technical concepts clearly in English.

> **💡 Note on Copyright:** To respect journal copyright policies, full PDFs are hosted on their respective publishers' platforms. Click any **DOI link** below to view the official publication.

---

## Featured Technical Case Studies

### 1. A proposed mobility and resource prediction method for seamless handover and service continuity in 5G small cell networks

* **Published in:** *PLOS One* (2026 — SCIE / Q1)
* **Official Link:** [Read full paper via DOI](https://doi.org/10.1371/journal.pone.0355372)

**The Engineering Problem:**  
As users move rapidly across dense 5G small-cell networks, frequent cell handovers can cause latency spikes or dropped connections. These increasing handovers relate directly to cell size, where small coverage radius cells (for example: Femtocell and Picocell) and barred-cell problem caused by the cells are out of service, out of resource or be congested due to a large number of accesses at the moment. The frequent handover failures can severely slow down the connection speed, create lag in service use, and reduce the users' quality of experience.

<div align="center">

  ![Figure_PLOS2](./PLOS_fig2.png)

  *An illustration of a mobile system that can predict which cell (base station) the user will arrive at in the near future and handle any potential problem by preparing another good cell for that user.*

</div>

**Proposed Solution:**
A proactive handover algorithm that can help the network system to predict the cell the user will move to in the future, based on the users' IDs and the cells' IDs, and predict the amount of radio resource the user may need at the time they arrive at the cells. 

**Benefits:**
- Early detection of barred cells / out of resource cells.
- Planning and preparing a new replacement cell for each user.
- User is assigned to that new cell immediately when they arrive and served without their device needing to search and perform authentication, authorization, saving a considerable amount of connection establishment time. 

**Technical Approach & Documentation Scope:**  
* Integrated **SUMO (Simulation of Urban Mobility)** traffic data with Python machine learning pipelines to predict user movement and allocate network resources ahead of time. Built the pipeline from scratch using **TensorFlow** and related **Python** libraries (matplotlib, scipy, numpy, binary encoder,...) for experiments: 
  - *Data set collection:* SUMO simulation scenario -> Data collection -> Data preprocessing -> Building neural network model and train -> Testing and tuning models
  - *Handover scheme and channel's behavior:* Define channel environment -> Write functions to create event (Random barred cells event, random interfering users,...) -> Create the proactive handover scheme -> Integrate neural network models (Mobility and Resource prediction models) into the scheme.
  - *System Integration & Evaluation:* Read given data -> Apply environment -> Apply the proactive scheme and regular scheme -> Compare and evaluate the results -> Visualize the results.
* Authored the end-to-end system methodology, mathematical formulations, and **3GPP-compliant** statistical validation reports (with hypothesis testing, accuracy metrics, and statistical metrics). 
* Visualized the results for convenient observation and discussion. Saved output files/results for reproducibility and time-saving validation. 

<div align="center">

  ![Figure_PLOS1](./PLOS_fig1.png)

  *Simulation scenario, created by overlapping a SUMO map with a homogeneous network in Python.*

</div>



<div align="center">

  ![Figure_PLOS4](./PLOS_fig4.png)

  *Illustration of the neural network structure (AR-RNN) used in the proactive handover algorithm.*

</div>

<div align="center">

  ![Figure_PLOS6](./PLOS_fig6.png)

  *Some results of how our proactive handover algorithm correctly predicts (red dot) the cells users will arrive at (cells colored in green), and steers the users away from these cells if it suspects they will be problematic, as well as arranging suitable cells (cells colored in yellow) for them before they arrive.*

</div>

---

### 2. A Novel Deep Learning Framework for Intrusion Detection Systems in Wireless Network

* **Published in:** *MDPI Future Internet* (2024 — SCIE / Scopus)
* **Official Link:** [Read full paper via DOI](https://doi.org/10.3390/fi16080264)

**The Engineering Problem:**  
Wireless attacks occur suddenly leaving a very thin window of reaction for the wireless system to deal with. Traditional rule-based Intrusion Detection Systems (IDS), thus, struggle to detect evolving cyber-attacks in wireless network traffic before the attack finishes and usually trigger high false-alarm rates.

<div align="center">

  ![Figure_](./Future_fig2.png)

  *Recorded normal data and the abnormal data from the attack from the monitoring system.*

</div>

**Proposed Solution:**  
Create an algorithm for anomaly prediction and classification to help increase the capability of dealing with future attack more effectively and more quickly for the intrusion detection system. Proposing a two-step strategy Hybrid Regression–Classification for dealing with unavoidable imbalanced categories in the monitoring data. 

<div align="center">

  ![Figure_Future1](./Future_fig1.png)

  *The proposed framework: IDS integrated with deep learning-based algorithm for anomaly data stream detection.*

</div>

**Benefits:**  
 - Help the intrusion detection system to detect the attacks earlier before they occur based on unusual patterns of monitoring data, so that the system can prepare the appropriate defense solution to deal with them.
 - Prevent high false negatives in prediction caused by an overwhelming amount of normal data compared to the occasional attack data.

**Technical Approach & Documentation Scope:**  
* Designed and documented a deep neural network detection pipeline using **TensorFlow** and **Scikit-learn** for detecting abnormal data flows and classifying them into proper categories. 
* Created clear data-preprocessing workflows, comparative benchmark tables, visual architecture flowcharts for reproducibility, and an interface with **Tkinter** for convenient observation.


<div align="center">

  ![Figure_Future2](./Future_fig3.png)

  *The whole framework is packed into an executable program with a graphical interface.*

</div>

---

### 3. Machine Learning-Based Power Quality Prediction in a Microgrid for Community Energy Systems
* **Published in:** *MDPI Energies* (2026 — SCIE / Scopus)
* **Official Link:** [Read full paper via DOI](https://doi.org/10.3390/en19081998)

**The Engineering Problem:**  
Our research here addresses the challenge of accurately predicting power quality fluctuations in renewable energy-based microgrids, where unpredictable energy generation and changing electrical loads make it difficult to maintain stable and reliable electricity.

**Proposed Solution:**
The contribution focuses on investigating the machine learning and deep learning techniques to improve the prediction ability of the system and support the intelligent power quality management development in community energy systems.

**Benefits:**  
Integrating deep learning-based algorithm into power grid helps the grid to detect anomalies in the power system. This is the cornerstone to develop smart and fully self-managing power grid systems in the future.

<div align="center">

  ![Figure_Ener1](./Energies_fig1.png)

  *The power microgrid system and the location of the experiment VSB-TUO in Czech Republic.*

</div>

**Technical Approach & Documentation Scope:**  
* Collect voltage (`U`), total harmonic distortion of voltage and current (`THD_u` and  `THD_i`) and short-term flicker severity of power (`P_st`) data from the power grid controlling system from the Centre for Energy and Environmental Technologies-Explorer (CEETe) in Czech Republic.
* Design a smart grid control system (proposed) to predict the disturbance in the change of `U`, `THD_u` and `THD_i`, and `P_st` monitoring by experiment and compare 9 different types of machine learning and deep learning-based prediction algorithms when applied on the power grid system.

<div align="center">

  ![Figure_Ener3](./Energies_fig3.png)

  *Predicted harmonic current value (orange line) versus the actual harmonic current value (blue line) - a result from our work.*

</div>

---
## Conference papers:
### 4. Distance-of-Pairs Based IQR a New Efficient Approach to Detect Outliers in GPS Trajectory  
* **Published in:** *AETA 2024* (2024 — LNEE / Scopus) — In-person Oral Presentation **in Brno, Czech Republic**.
* **Official Link:** [Read full paper via DOI](https://doi.org/10.1007/978-981-95-7534-3_16)

**The Engineering Problem:**  
Mobility acquisitions usually suffer from outliers (incorrect positions of an object/subject) due to the limitation of technology and imperfect environment. In fast-responding systems, such as mobile networks, such outliers can cause wrong pattern recognition and wrong prediction for algorithms used when it comes to trajectory prediction. To overcome that, the system demands a simple, lightweight method that can detect and correct the outliers, while maintaining low memory consumption.

**Proposed Solution:**  
This research proposes a method to detect incorrect position of a subject (For example: vehicles, people...) created from two simple mathematical concepts: the well-known Inter-Quartile-Range (IQR) - an outlier detection method in statistics, and the Euclidean distance calculation between two points in space to detect where the outlier is automatically and replace it with more logical positions. The method is called distance-of-pairs-based IQR.

<div align="center">

  ![Figure_Aeta1](./Aeta_fig1.png)

  *The block chart of the proposed distance-of-pair-based IQR method.*
  
</div>

**Benefits:**  
The distance-of-pair-based IQR approaches help the system to detect and correct the wrong positions of the subject, maintaining clean, proper data for feeding into the prediction models, while operating at very fast speed and taking a negligible amount of memory.

**Technical Approach & Documentation Scope:**  
* Created SUMO simulation and collect the trajectory data of the virtual vehicles.
* Defined the algorithm distance-of-pair-based IQR.
* Performed the experiment and evaluated the algorithm's performance, including: using statistics and comparing the algorithm with other popular outlier detection methods: Moving pandas, Scikit-learn Mobility and TRACLUS.



<div align="center">

  ![Figure_Aeta3](./Aeta_fig3.png)

  *Apply distance-of-pair-based IQR method to detect and correct the wrong positions in GPS data.*
  
</div>

<div align="center">

  ![Figure_Aeta4](./Aeta_fig4.png)

  *Comparison of the proposed method with other approaches.*
  
</div>

---
### 5. A New Approach to Mobility Prediction in Small Cell and Femtocell Networks Using Cells’ Identities
* **Published in:** *2025 IEEE 11th International Conference on Network Softwarization* (NetSoft 2025 — Budapest, Hungary) — In-person Oral Presentation in Budapest, Hungary
* **Official Link:** [Read full paper via DOI](https://doi.org/10.1109/NetSoft64993.2025.11080577)

**The Engineering Problem:**  
Predicting users' mobility based on coordinates `(x, y)` carries the risk of drifting effect, an unavoidable phenomenon caused by the nature of every prediction algorithm regardless of whether it is statistical, filter-based, or machine learning-based. This effect reduces the accuracy of the prediction dramatically as the more steps/more positions the model tries to predict in the future.

<div align="center">

  ![Figure_Netsoft2](./Netsoft_fig2.png)

  *The illustration of drifting effect in coordinates-based prediction approaches.*
  
</div>

**Proposed Solution:**
In mobile network, each cell (base station) has its own distinct ID for better network management. Using their IDs as the prediction targets can help to avoid the drifting effect due to the fact that IDs are categorical values, not numeric values like `(x, y)` coordinates. So, transforming IDs into binary codes and using them for prediction not only eliminates the drifting effect entirely, but also improves the chance of correcting wrong predictions later based on the distance of the cells and differences in the number of binary bits each cell is encoded.

**Benefits:**  
 - Cell-based prediction helps eliminate the drifting effect of the Euclidean coordinates.
 - Improve prediction since binary encoded categorical values show more distinction than the standardized/normalized numerical values for the algorithms to predict, especially Machine learning-based algorithm.

**Technical Approach & Documentation Scope:**  
* Set up SUMO simulation and collect the trajectories data.
* Built an algorithm for training and prediction (A Long Short-Term Memory (LSTM) based model is used).
* Experimented and validated the results.

<div align="center">

  ![Figure_Netsoft3](./Netsoft_fig3.png)

  *The prediction results when applying the cell-based prediction approach. The drifting effect is eliminated entirely.*
  
</div>

---

### 6. Cell Stay Time Characteristics Exploration in Beyond 5G Small Cells
* **Published in:** *2024 International Conference on Software, Telecommunications and Computer Networks* (SoftCOM 2024 — Split, Croatia, IEEE)
* **Official Link:** [Read full paper via DOI](https://doi.org/10.23919/SoftCOM62040.2024.10721745)

**The Engineering Problem:**  
Cell Stay Time (**CST**) is a foundational metric for handover prediction, resource reservation, and Ultra-Reliable Low-Latency Communication (URLLC) in 5G and future 6G networks. However, previous studies primarily analyzed large macro-cells under simplified linear movement with small user counts—often assuming CST follows a **Gamma distribution**. In dense **Beyond 5G** small-cell deployments (`radius <= 1,000 m`) with realistic, non-linear urban traffic, CST's true statistical behavior remained largely unexplored.

<div align="center">

  ![Figure_Softcom1](./Softcom_fig1.png)

  *The illustration of CST - the duration of time a user spends inside a cell.*
  
</div>

**Proposed Solution:**  
A large-scale statistical investigation of small-cell CST across coverage radii ranging from **50 m to 1,000 m** in Ultra-Dense Homogeneous Networks (**UDHNets**). Using **Maximum Likelihood Estimation (MLE)** and **Kolmogorov–Smirnov (K–S)** goodness-of-fit testing across **60+ probability distributions**, the study identifies the **Burr distribution** as the most accurate fit for small-cell CST and establishes validated **Linear Regression** models linking CST mean and variance directly to cell radius `R`.

**Benefits:**  
* Proves that small-cell CST (coverage radius `< 1,000 m`) deviates from the classical Gamma distribution and follows the **Burr distribution**, which handles heavy tails and GPS outliers effectively.
* Demonstrates statistically significant linear relationships for CST mean (`μ_CST(R) = 0.162R + 14.012`) and variance (`σ²_CST(R) = 24.093R - 714.28`), enabling operators to predict dwell times, optimize handover/resource allocation, and tune network slices in real time.

**Technical Approach & Documentation Scope:**  
* Configured large-scale urban mobility simulations using **SUMO** and **OpenStreetMap (OSM Wizard)** and applied homogeneous maps across **11 coverage layers (50 m – 1,000 m)** created from Python.
* Executed **MLE** parameter estimation and **K–S hypothesis testing** comparing Gamma, Burr, Beta, Exponential, and 60+ candidate distributions to choose the best fitted distribution for the CST.
* Verified normality using **Shapiro–Wilk** and **D'Agostino's K²** tests, fitted Linear Regression models with **95% confidence and prediction intervals**, and confirmed significance via **T-tests** (`p-value < 0.01`).



<div align="center">

  ![Figure_Softcom](./Softcom_fig2.png)

  *Proving CST is more likely to follow a Burr distribution.*
  
</div>

<div align="center">

  ![Figure_Softcom](./Softcom_fig3.png)

  *CST's mean follows a linear model.*
  
</div>

<div align="center">

  ![Figure_Softcom](./Softcom_fig4.png)

  *CST's variance also follows a linear model.*
  
</div>

---

### 7. High-Speed Users' Mobility Prediction Scheme Based on Deep Learning for Small Cell and Femtocell Networks
* **Published in:** *ICERA 2021 — Springer Lecture Notes in Networks and Systems (LNNS, vol. 366, 2022 — Scopus)* — Online oral presentation via the conference's online meeting platform.
* **Official Link:** [Read full paper via DOI](https://doi.org/10.1007/978-3-030-92574-1_47)

**The Engineering Problem:**  
In 5G Heterogeneous Networks (**HETNETs**), femtocells (**HgNB**) provide high capacity and flexible deployment but have very short coverage ranges (~30–40 meters). When users travel at high speeds (such as in taxis and buses averaging 80 km/h and reaching up to 120 km/h), base stations have extremely limited time to complete handovers and pre-allocate radio resources to maintain QoS/QoE. Traditional statistical approaches (Kalman Filters, Markov chains, Bayesian networks) struggle to model complex, time-sampled multi-user trajectories across large urban areas.

**Proposed Solution:**  
A dual-branch **Autoregressive Gated Recurrent Unit (`AR-GRU`)** deep learning model designed to predict **multiple future locations** simultaneously for **multiple high-speed users**. The architecture combines **One-Hot encoded User IDs** with sliding-window `(x, y)` trajectory segments (`b` look-back steps), autoregressively feeding each step's predicted location back into the GRU cells to maintain temporal context across multi-step forecasts.

**Benefits:**  
* **High-accuracy multi-step prediction:** With `b = 16` look-back steps, predicts **1 to 4 steps ahead** with mean Euclidean distance errors largely under 10 meters and `R² > 0.998`.
* **Efficient, lightweight deployment:** Significantly outperforms standard `GRU`, `LSTM`, and `DNN` baselines while matching `AR-LSTM` accuracy with **24% fewer hidden-layer parameters** (9,216 vs. 12,160), reducing memory footprint and training cost.
* **Cross-city generalization:** Demonstrates consistent MSE and `R²` performance across three distinct real-world urban maps (**Singapore, Berlin, and Paris**).

**Technical Approach & Documentation Scope:**  
* Generated 6-hour high-speed urban traffic datasets (up to 120 km/h, 1-second GPS sampling) across **Singapore** (20 km², 60 vehicles), **Berlin** (12 km², 40 vehicles), and **Paris** (10 km², 30 vehicles) using **SUMO**.
* Formulated and documented the dual-branch **AR-GRU** architecture (One-Hot user-ID branch + coordinate branch, MSE loss, Adam optimizer with `lr = 0.001`) and evaluated look-back windows (`b = 2` to `22`) and prediction horizons (`1` to `6` steps ahead).
* Benchmarked **AR-GRU** against **AR-LSTM, GRU, LSTM, and DNN** using MSE, `R²`, distance-error histograms, Cumulative Distribution Functions (**CDF**), and multi-step trajectory plots.

<div align="center">

  ![Figure_Icera1](./Icera_fig1.png)

  *The simulated areas in Singapore, Paris, and Berlin.*

</div>

<div align="center">

  ![Figure_Icera3](./Icera_fig3.png)

  *The comparisons between AR–GRU and four other models. From upper left to lower right are the examples of 1 step, 2 steps, 3 steps, and 4 steps ahead prediction.*

</div>

---

### 8. A deep learning-based model for High-Speed Users' Mobility Prediction in Small Cell and Femtocell Networks
* **Published in:** *2021 29th Telecommunications Forum (TELFOR 2021 — IEEE)* — Online oral presentation via the conference's online meeting platform.
* **Official Link:** [Read full paper via DOI](https://doi.org/10.1109/TELFOR52709.2021.9653254)

**The Engineering Problem:**  
Due to the limited 30–40 meter coverage radius of 5G femtocells (HgNB), serving fast-moving vehicular users requires rapid connection setup and proactive resource allocation. Solving this purely through hardware upgrades increases deployment complexity and cost, while classical software methods (trilateration, RF pattern matching, Kalman Filters, Markov models, SVM, and linear regression) struggle with complex, continuous time-sampled urban traffic.

**Proposed Solution:**  
The **foundational** dual-branch **Long Short-Term Memory (`LSTM`)** deep learning model (which established the baseline for our subsequent multi-city autoregressive `AR-GRU` research). The model fuses **One-Hot encoded User IDs** with sliding-window `(x, y)` coordinate trajectories into a combined input tensor `(Batch, b, m+2)` to forecast multiple future positions for high-speed vehicles.

**Benefits:**  
* **Outperforms classical and baseline models:** Surpasses **Linear Regression (`LR`)**, **Baseline (`BL`)**, **DNN**, and standard **GRU** in multi-step distance-error CDFs, while reaching minimum validation MSE faster than GRU for 1- and 2-step forecasts.
* **Cost-effective software benchmark:** With `b = 14` look-back steps, predicts **1 to 3 steps ahead** (~22 m to 66 m ahead at 80 km/h) with Euclidean distance errors mostly below **15 meters**, providing the validated benchmark that guided our later autoregressive and Cell-ID architectures.

<div align="center">

  ![Figure_Telfor1](./Telfor_fig1.png)
  
  *A simulated area in London.*

</div>

**Technical Approach & Documentation Scope:**  
* Built a **SUMO** vehicular mobility dataset on a real **London** map featuring **100 vehicles** (taxis, buses, and personal vehicles; 80 km/h average speed, 120 km/h max; 1-second GPS sampling), partitioned into Training, Validation, and Testing splits.
* Designed and documented the dual-input **LSTM** architecture (1 hidden layer, 14 neurons, 6,552 parameters, MSE loss, Adam optimizer with `lr = 0.001`), complete with forget/input/output gate formulations and layer-by-layer network flow diagrams.
* Conducted look-back window tuning (`b = 2` to `20`), multi-step error histogram analysis (`1` to `4` steps ahead), and Cumulative Distribution Function (**CDF**) benchmarks comparing **LSTM, GRU, DNN, Linear Regression (`LR`), and Baseline (`BL`)**.

<div align="center">

  ![Figure_Telfor5](./Telfor_fig5.png)

  *The Mean Squared Error (MSE) at different numbers of look-back steps.*

</div>

<div align="center">

  ![Figure_Telfor7](./Telfor_fig7.png)

  *The CDF of distance error between LSTM and four other models.*

</div>

---

## Complete List of Publications (2021–2026)

1. **[PLOS One, 2026]** Nguyen Dang Dinh K, Fazio P, Voznak M. *"A proposed mobility and resource prediction method for seamless handover and service continuity in 5G small cell networks."* `PLOS One 21(8): e0355372`. — [DOI](https://doi.org/10.1371/journal.pone.0355372)
2. **[MDPI Future Internet, 2024]** Nguyen Dang, Khoa Dinh, P. Fazio, M. Voznak. *"A Novel Deep Learning Framework for Intrusion Detection Systems in Wireless Network."* `Future Internet 16(8): 264`. — [DOI](https://doi.org/10.3390/fi16080264)
3. **[MDPI Energies, 2026]** Jahan I, Khoa Nguyen Dang Dinh, Blazek V, Snasel V, Misak S, et al. *"Machine Learning-Based Power Quality Prediction in a Microgrid for Community Energy Systems."* `Energies 19(8): 1998`. — [DOI](https://doi.org/10.3390/en19081998)
4. **[Springer LNEE, 2026]** Dinh, K.N.D., Le, A.T., Fazio, P. *"Distance-of-Pairs Based IQR: A New Efficient Approach to Detect Outliers in GPS Trajectory."* `AETA 2024, Lecture Notes in Electrical Engineering, vol 1573`. — [DOI](https://doi.org/10.1007/978-981-95-7534-3_16)
5. **[IEEE NetSoft, 2025]** K. N. D. Dinh, P. Fazio, E. Chromy. *"A New Approach to Mobility Prediction in Small Cell and Femtocell Networks Using Cells' Identities."* `2025 IEEE 11th Int. Conf. on Network Softwarization (NetSoft)`. — [DOI](https://doi.org/10.1109/NetSoft64993.2025.11080577)
6. **[IEEE SoftCOM, 2024]** M. Voznak, K. N. D. Dinh, E. Chromy. *"Cell Stay Time Characteristics Exploration in Beyond 5G Small Cells."* `2024 Int. Conf. on Software, Telecommunications and Computer Networks (SoftCOM)`. — [DOI](https://doi.org/10.23919/SoftCOM62040.2024.10721745)
7. **[Springer LNNS, 2022]** Dinh Nguyen Dang, K., Fazio, P., Voznak, M. *"High-Speed Users' Mobility Prediction Scheme Based on Deep Learning for Small Cell and Femtocell Networks."* `ICERA 2021, Lecture Notes in Networks and Systems, vol 366`. — [DOI](https://doi.org/10.1007/978-3-030-92574-1_47)
8. **[IEEE TELFOR, 2021]** K. D. N. Dang, P. Fazio, M. Voznak. *"A deep learning-based model for High-Speed Users' Mobility Prediction in Small Cell and Femtocell Networks."* `2021 29th Telecommunications Forum (TELFOR)`. — [DOI](https://doi.org/10.1109/TELFOR52709.2021.9653254)