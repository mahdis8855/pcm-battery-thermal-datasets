# Source studies

Nine published studies and one set of simulations run by the authors. Every case in both datasets
carries its source in the `source_paper` field, and the exact figure or table it was read from in
`source_figure`. No record is left without a source.

Use `source_paper` as the grouping variable when holding out a whole study to test how far a model
carries over.

## Contributions

| `source_paper` value | Study | Enhancement | PCM(s) | Nano cases | Fin cases | C-rate |
|---|---|---|---|---:|---:|---|
| `Huynh2021 (energies)` | Huynh et al. 2021 | nanoparticle, fin, pure PCM | n-octadecane | 6 | 6 | 3-5 |
| `Ismail2025` | Ismail et al. 2025 | fin, pure PCM | n-octadecane | 0 | 16 | 5 |
| `Javani-2014` | Javani et al. 2014 | pure PCM | n-octadecane | 4 | 4 | 2 |
| `Jyang2023` | J. Yang et al. 2023 | fin, pure PCM | n-octadecane | 0 | 7 | 8 |
| `Kumar2025` | Kumar & Gupta 2025 | nanoparticle, fin, pure PCM | RT-42, capric acid, n-eicosane, n-octadecane | 36 | 86 | 1-7 |
| `Paciolla2024` | Paciolla & Papurello 2024 | fin, pure PCM | n-octadecane | 0 | 5 | 1-2 |
| `Ping2018` | Ping et al. 2018 | fin, pure PCM | n-docosane, n-pentacosane, n-tetracosane | 0 | 10 | 2-3 |
| `Taghilou2022` | Taghilou & Mohammadi 2022 | nanoparticle, pure PCM | n-octadecane | 11 | 8 | 8 |
| `Yang2023` | Yang et al. 2023 | fin, pure PCM | n-octadecane | 0 | 9 | 4 |
| `USER (own CFD)` | This work | nanoparticle, pure PCM | RT-25 | 34 | 0 | 1-5 |
| **Total** | | | 8 PCM types | **91** | **151** | **1-8** |

Fin counts include the pure-PCM cross-reference baselines carried over from the nanoparticle
studies. Filter on `is_cross_reference_baseline` to separate them.

## How the cases were recovered

Most sources report their transient results only as figures. For these, the temperature and
liquid-fraction curves were digitized and sampled along the time axis. Where a study tabulated
endpoint values, such as a peak temperature against a varied parameter, those were transcribed
directly. The `data_type` field records which of the two applies.

The 34 cases from the authors' own simulations use a coupled electrochemical and thermal model of a
pouch cell, with a standard battery heat-source model and an enthalpy-based melting method. The
model was checked against experimental data before it generated these cases. Because the authors
generated them, they carry a complete and exact set of operating conditions and material
descriptors.

## References

1. Huynh, V.-T., Chang, K. & Lee, S.-W. One-dimensional and three-dimensional numerical
   investigations of thermal performance of phase change materials in a lithium-ion battery.
   *Energies* **14**, 8386 (2021). https://doi.org/10.3390/en14248386
2. Ismail, M., Panter, J. R. & Landini, S. Numerical investigation of fin geometries on the
   effectiveness of passive, phase-change material-based thermal management systems for lithium-ion
   batteries. *Appl. Therm. Eng.* **262**, 125216 (2025).
   https://doi.org/10.1016/j.applthermaleng.2024.125216
3. Javani, N., Dincer, I., Naterer, G. F. & Yilbas, B. S. Heat transfer and thermal management with
   PCMs in a Li-ion battery cell for electric vehicles. *Int. J. Heat Mass Transf.* **72**, 690-703
   (2014). https://doi.org/10.1016/j.ijheatmasstransfer.2013.12.076
4. Yang, J. et al. Optimizing PCM-fin structure Li-ion battery thermal management system under
   mechanical vibrational condition: a comparative study. *Int. J. Heat Mass Transf.* **217**,
   124669 (2023). https://doi.org/10.1016/j.ijheatmasstransfer.2023.124669
5. Kumar, R. & Gupta, A. K. Thermal management of 3D lithium-ion pouch cell under fast discharging:
   a multi-scale multi-domain (MSMD) framework with phase change material, nanoparticle and metal
   foam. *Int. J. Heat Mass Transf.* **242**, 126858 (2025).
   https://doi.org/10.1016/j.ijheatmasstransfer.2025.126858
6. Paciolla, P. & Papurello, D. Improved thermal management of Li-ion batteries with phase-change
   materials and metal fins. *Batteries* **10**, 190 (2024).
   https://doi.org/10.3390/batteries10060190
7. Ping, P., Peng, R., Kong, D., Chen, G. & Wen, J. Investigation on thermal management performance
   of PCM-fin structure for Li-ion battery module in high-temperature environment. *Energy Convers.
   Manag.* **176**, 131-146 (2018). https://doi.org/10.1016/j.enconman.2018.09.025
8. Taghilou, M. & Mohammadi, M. S. Thermal management of lithium-ion battery in the presence of
   phase change material with nanoparticles considering thermal contact resistance. *J. Energy
   Storage* **56**, 106029 (2022). https://doi.org/10.1016/j.est.2022.106029
9. Yang, J. et al. Effect of mechanical vibration on thermal performance of PCM-fin structure Li-ion
   battery thermal management system under high-rate discharge and high-temperature environment.
   *Int. J. Heat Mass Transf.* **217**, 124722 (2023).
   https://doi.org/10.1016/j.ijheatmasstransfer.2023.124722
10. Nasiri, M. & Hadim, H. Advanced numerical validation of integrated electrochemical-thermal
    models for PCM-based Li-ion battery thermal management system. *Energies* **18**, 3386 (2025).
    https://doi.org/10.3390/en18133386 (validation of the model behind the authors' own cases)
11. Faraji, H., El Alami, M. & Arshad, A. Investigating the effect of single and hybrid
    nanoparticles on melting of phase change material in a rectangular enclosure with finite heat
    source. *Int. J. Energy Res.* **45**, 4314-4330 (2021). https://doi.org/10.1002/er.6095
    (two-step mixing model used for the copper-aluminum effective conductivity)

Cite the original study when a result rests on a single source. The datasets redistribute values
read from published figures, not the figures themselves.
