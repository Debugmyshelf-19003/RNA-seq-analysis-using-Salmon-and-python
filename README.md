# RNA-seq-analysis-using-Salmon-and-python
--------------------------------------------------------------------------------------------------------------------------------------------
RNA-seq Analysis of Mice with PBS and LncPHx2/ASO1 treatment during Liver Regeneration using Salmon and Python
Georgetown University, fall 2026
--------------------------------------------------------------------------------------------------------------------------------------------
Abstract
--------------------------------------------------------------------------------------------------------------------------------------------
The project analyzes publicly available mouse RNA-seq data from Huang et al.(2015) to investigate the transcript expression patterns linked to liver regeneration with PBS and LncPHx2 targeted antisense oligonucleotide (ASo1) treatment. The nine data samples used in the salmon and python analyzes were obtained from the NCBI Gene Expression Omnibus (GEO), which include three conditions, PBS/Sham, PBS/PHx, and LncPHx2_ASO1/Phx. The range for salmon mapping rates is from 71.96% to 80.90%, with remaining 41,127 transcripts after expression filtering. The principal component analysis (PCA), transcript heatmap, and sample correlation heatmap, was used to see the expression changes across samples, and biological replicate similarity. This project provides an exploratory computational second look of the original publication using a different RNA-seq workflow.

--------------------------------------------------------------------------------------------------------------------------------------------
Introduction
--------------------------------------------------------------------------------------------------------------------------------------------
Liver has regenerative ability following any injury or surgery, and the process includes changes in gene expressions, DNA replication, and hepatocyte proliferation, with many regulatory mechanisms like long noncoding RNA (IncRNA). Many studies involve these studies with partial hepatectomy (PHx). one of them is Huang et al.(2015), which focuses on LncPHx2 (lncRNA) that acts as a negative regulator for hepatocyte proliferation during liver regeneration. The study uses antisense oligonucleotide (LncPHx2_ASO1) knockout treatment to understand LncPHx2 role. The project goal was to reanalyze a subset of the RNA-seq dataset used in the study, with Salmon and Python, and investigate the transcript expression changes linked to partial hepatectomy and ASO1 treatment. The project focuses on two biological comparisons:
- PBS/Sham vs. PBS/PHx : changes in expression during liver regeneration with sham surgery compared to after partial hepatectomy (PHx) surgery.
- PBS/PHx vs. LncPHx2_ASO1/PHx: looking for expression changes during liver regeneration affected by the ASO1 treatment.
#The post hepatectomy samples after 48hrs are expected to show different expression from the sham controls compared to PHx and further differences with ASO1 treated mice vs. PBS treated mice after PHx surgery.

--------------------------------------------------------------------------------------------------------------------------------------------
Materials and Methods
--------------------------------------------------------------------------------------------------------------------------------------------
The project’s RNA-seq dataset of Mouse (Mus musculus) was selected from the NCBI Gene Expression Omnibus (GEO) with accession GSE70283. This study includes four experimental groups, but only three were used in this project, each with three samples after 48hrs. The original experiments had mice treated with PBS or LncPHx2_ASO1 before the sham or partial hepatectomy surgery.

Table 1: selected dataset
|Groups                |Experimental conditions                 |SRA accession
|A                     |PBS/Sham                                |SRR2078801, SRR2078803, SRR2078805
|B                     |PBS/PHx                                 |SRR2078807, SRR2078809, SRR2078811
|C                     |LncPHx2_ASo1/PHx                        |SRR2078819, SRR2078821, SRR2078823
To make it easier, the table1 groups the experimental conditions in A, B, and C. Group A is a surgical control group, while group B is a liver regeneration control group. Whereas group C is for the mice undergoing liver regeneration after ASO1 knock down treatment.

These raw RNA-seq dataset were downloaded from the NCBI Sequence Read archive, with SRA toolkit (prefetch) converting it into FASTQ files. SDSC expanse computing system was used with linux commands and SLURM scripts to perform these computational analysis jobs. The Salmon pipeline (version 0.14.1) was used to quantify the transcripts against the GENCODE M39 mouse reference transcriptome. The Salmon pipeline was selected as I didn't need any genome wide alignment in my project and just wanted transcript expression variability.

These transcripts per million (TPM) value files after Salmon from nine samples were then further combined into one TPM matrix. The low transcripts were removed with TPM≥ 1 in at least two samples, and converted into logarithmic values, to make it easier to interpret and plot with log₂(TPM + 1). The analysis further uses Python libraries, pandas,NumPy, Matplotlib, and scikit-learn. The two PCA analysis plots include all transcripts and the top 2000 most variables transcript. A transcript expression heatmap with the top 50 variable and sample correlation heatmap were also made to analyze the transcript expression patterns and biological sample similarity.

--------------------------------------------------------------------------------------------------------------------------------------------
Results
--------------------------------------------------------------------------------------------------------------------------------------------
The project uses Salmon to successfully generate transcript estimates for the nine samples as shown in table 2, with mapping rates from 71.96% to 80.90%, and an average of approx. 77.33%.

Table 2: Salmon mapping rates for the three experimental groups
|Samples          |Group           |Mapping rates (%)
|SRR2078801       |A               |76.67
|SRR2078803       |A               |78.40
|SRR2078805       |A               |72.95
|SRR2078807       |B               |79.70
|SRR2078809       |B               |79.16
|SRR2078811       |B               |80.56
|SRR2078819       |C               |71.96
|SRR2078821       |C               | 80.90
|SRR2078823       |C               |75.66
The table shows group B (PBS/PHx) with the highest average of mapping rates of 79.81% with the smallest variation within the samples, Whereas group C (LncPHx_2/PHx) shows the most sample variation, with lowest SRR2078819, and highest being the SRR2078821. This shows that mapping efficiency is different among samples within the same experimental groups.

The transcript filtering was performed to reduce the initial expression matrix of 480,180 entries from nine samples to 41,127 for further analysis. The reduction indicates that many of the transcripts did not meet the minimum threshold, and also limits the influence of the minimally expressed transcripts and allows the most significant ones. The PCA of these transcripts shows 23.1% PC1 variance, and 18.0% with PC2, making it a total of 41.1% variation. this can be seen in Figure 1 PCA (all filtered transcripts) of the figures folder.

The second PCA was done using just the top 2000 variable transcripts. This change explains the 31.3% variance with PC1 and 16.7% with PC2, making it a total variance of 48.0%. this can be seen in Figure 2 PCA (top 2000 transcripts) of the figures folder

The higher variable transcripts percentage for the top 2000 PCA is due to the concentration of the most expression variance proportion. The higher combined variation does not demonstrate improved biological group separation, as both PCA uses different expression matrices. The top 2000 PCA shows a clear group cluster, with 8819 having the greatest change between the two PCA. The 52% unexplained variation among the samples might be due to the difficulty to fully be analyzed in a two dimensional plot. Even with some group overlaps, the genes can exhibit significant expression changes which were not captured by just two PCA components.

The expression heatmap of the top 50 variable transcripts were generated across the three groups, to show the expression differences at individual transcript level. These help investigate if the biological samples exhibit similar expression patterns or any dramatic changes across the experimental groups. As the transcripts were selected variably and not statistically, they only displayed the most transcripts, and not the gene expression. this can be seen in the Figure 3 Heatmap of the figures folder,

Sample correlation analysis was done on the nine samples to show any similarities or changes in transcript expressions. The lowest correlation was approx. 0.656. The lowest sample correlation was from LncPHx2_ASO1/PHx (group C), SRR2078819 compared to other samples from within the same group of about 0.68 to 0.70, while its correlation to PBS/PHx sample group is about 0.66 to 0.68. The same sample SRR2078819 also shows the lowest salmon mapping rate of 71.96%. The figure 4 explains that not all the samples from the same group exhibit the similar expression variation. The greater expression similarity between the sample SRR2078819 and PBS/PHx is different from the predicted observation of finding similar expression within the same groups. this can be seen in the Figure 4 correlation of the figures folder. the lower expression of SRR2078819 among all nine samples means higher expresion variability compared to other groups. 

--------------------------------------------------------------------------------------------------------------------------------------------
Discussion
--------------------------------------------------------------------------------------------------------------------------------------------
The project successfully uses Salmon based workflow to quantify transcript abundance for all nine samples, with PCA showing the transcript selecting influence but also the experimental group clusters expression, with ASO1 treated scattered around the most. The expression and correlation heatmap provides more information on sample relationships, and further provides evidence of the sample SRR2078819 having higher transcript variablity among all groups. These findings can be due to biological variation among mice, different treatment responses, or any technical problem. The sample does have the lowest Salmon mapping rate, though it can’t be just due to technical problems, and further investigation is needed. Even though the project analysis does not provide information on the biological processes, it gives a new approach to see the transcript variability complexity that might reflect those processes. The sample variability differences can also be due to the individual biological responses to the surgery and treatments.

The PBS/PHx and LncPHx2_ASO1/PHx groups both undergo partial hepatectomy surgery, but have different treatments. The analysis from figure1, 2, and 3, shows the variability with ASO1 treated mice, showing something significant and needs to be explored. The sample variable differences within its group C particularly SRR2078819, also informs of the different transcriptional responses to treatment. 

The initial prediction of finding similar expressions within the same experimental conditions is found to be null. The correlation heatmap also provides evidence to group C with ASO1/PHx. These findings might be due to the additional biological or technical factors, though the results are not enough to give solid evidence of a treatment specific transcriptional response.

The original publication Huang et al.(2015) studies the gene expression differences linked to liver regeneration and LncPHx2 depletion. There are two figures that correlate to this project. The PBS/Sham vs. PBS/PHx finding correlates to the original paper’s figure 4A, where they found 1973 upregulated genes and 1915 downregulated genes after partial hepatectomy with PBS treated mice compared with the Sham control group. The project also identifies the overall expression variables though with transcripts, across PCA, and heatmaps.

The PBS/PHx vs. LncPHx2_ASO1/PHx finding correlates to the original figure 4C, where they found 531 upregulated genes and 291 downregulated genes with ASO1 treatment compared with PBS treated mice both underwent partial hepatectomy surgery. The original paper explains these changes to biological processes like DNA replications and cellular proliferation, including Mcm2, Mcm3, Mcm7, Pold1, and E2f1, following LncPHx2 depletion (figure 4E and 4F of the original paper). These can explain the expression differences among the group C samples, as they are very part of the PCA too. Even though the project does not gives information on those genes individually, it explains the transcript expression variability under the same group C.

The project examined the transcript expression changes among the experimental groups and within the same group too. The ASO1 treated samples variability across all the analysis needs further examination for treatment associated with expression differences. The table 3 shows the different computational approach between the two studies.
Table 3:
|Original paper Huang et al.(2015)                  |Current project
|4 group; 12 samples                                |3 group; 9 samples
|STAR and Cuffdiff                                  |Salmon and Python
|Gene expression analysis                           |Transcript expression analysis
|Differential expression analysis                   |Exploratory analysis
|Biological Functional pathway analysis                        |PCA, heatmaps

The different computational approach and research study explains many of the visualization differences generated from this project. Even with the same experimental conditions, this project gives complementary data of global transcript expression compared to the original’s direct differential expression results.

--------------------------------------------------------------------------------------------------------------------------------------------
Limitations
--------------------------------------------------------------------------------------------------------------------------------------------
The project only uses three of the experimental group, excluding the LncPHx2_ASO1/Sham group, which includes the effects of ASo1 treatment in non-regenerative liver. The FastQC and MultiQC were not performed, making it harder to explain the potential technical variation. The statistical differential expression analysis and functional pathway analyses as the original paper were not performed either, thus the project can not confirm the LncPHx2 depletion effect on proliferation related genes or the biological pathways/mechanisms associated with it. Further analyses with these can be used to compare the gene expression data to the original paper.

--------------------------------------------------------------------------------------------------------------------------------------------
Conclusion
--------------------------------------------------------------------------------------------------------------------------------------------
Salmon and python were successfully used in this project to investigate the transcript expression patterns in the three groups PBS with sham surgery, PBS mice with partial hepatectomy, and LncPHx2_ASO1 treated mice with partial hepatectomy. The PCA analyses not only shows importance on transcript selection influences but also gives information on transcript expression variabilities of all three groups, particularly among the ASO1 treated group. Even though the findings are not directly similar to the original paper, the project gives a different approach at the analysis of mouse liver regeneration with partial hepatectomy surgery and ASO1 treatment using the subset of the same publicly available RNA-seq dataset.

--------------------------------------------------------------------------------------------------------------------------------------------
Data
--------------------------------------------------------------------------------------------------------------------------------------------
RNAseq data is available through NCBI GEO : GSE70283

For SLURM scripts, copy or download the repository. the scripts uses the original modules, slurm partition, lustre, time setting and CPU memory. make sure to change the account to your SLURM allocation. the toolkit needed are SRA toolkit (version 2.10.9), Salmon (version 0.14.1) for this. after creating your project directory, and slurp allocation, and SRA prefetch files -> convert them into FASTQ files -> change this file through reference and salmon indexing. At the end one will have these downloaded file, sra_downloads/, raw_fastq/, mouse_reference/, salmon_findex/, and salmon_quan/. these scripts are in the SLURM folder and can be used after the changes made with your allocation account, file pathway, and #sbatch settings. 

For python scripts, after the python installed and making sure salmon quantification file is there. use the TPM matrix script format eh python folder to convert the combined file into matrix and csv files. these files were used to get the table 1 and labels match for the PCA plots. the other scripts, PCA, hetamap and correlation heatmap can be sued to generate the visualization plots. the figures from the figure folder in the repository can be used to check. Make sure to check the scripts with Bash syntax before starting, as the path has been changes, so anyone can use it. 

--------------------------------------------------------------------------------------------------------------------------------------------
References 
--------------------------------------------------------------------------------------------------------------------------------------------
Huang L, Damle SS, Booten S, Singh P et al. Partial Hepatectomy Induced Long Noncoding RNA Inhibits Hepatocyte Proliferation during Liver Regeneration. PLoS One 2015;10(7):e0132798. PMID: 26207833.
NCBI Gene Expression Omnibus. GSE70283. https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE70283
Nfcore : https://nf-co.re/rnaseq/usage 
SRA toolkit: https://github.com/ncbi/sra-tools/wiki/08.-prefetch-and-fasterq-dump
SDSC: https://hpc-training.sdsc.edu/hpc-training-docs/sdsc-summer-institute-2024/2.4_batch_computing/
Pandas: https://pandas.pydata.org/docs/user_guide/visualization.html#visualization-scatter
W3school: https://www.w3schools.com/python/matplotlib_pyplot.asp.  and https://www.w3schools.com/python/python_pip.asp 
Scikit-learn: https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html 
Matplotlib: https://matplotlib.org/stable/api/colorizer_api.html

--------------------------------------------------------------------------------------------------------------------------------------------
Tools/software used
--------------------------------------------------------------------------------------------------------------------------------------------
Nextflow	25.04.8
SingularityPRO	4.1.2
Conda	4.10.1
OpenJDK	17.0.18
GENCODE M39 mouse reference transcriptome
SRA toolkit 2.10.9 -> prefetch and fasterq-dump
Salmon 0.14.1
Python -> pandas, NumPy, Matplotlib, scikit-learn
