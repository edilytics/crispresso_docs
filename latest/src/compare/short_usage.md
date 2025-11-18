
<div x-data="{ open: false }" style="margin-top: 2.5em;">
  <button
    @click="open = ! open"
    :aria-expanded="open"
    aria-controls="usage-parameters"
    style="font-size: 2rem;"
    x-text="`CRISPRessoCompare Parameter List ${!open ? '(Show)' : '(Hide)'}`"
  >CRISPRessoCompare Usage (Show/Hide)</button>
  <p x-show="open" id="usage-parameters">
    CRISPRessoCompare<a href="../parameters.md#name"><code>‑‑name</code></a> <a href="../parameters.md#display_name"><code>‑‑display_name</code></a> <a href="../parameters.md#output_folder"><code>‑‑output_folder</code></a> <a href="../parameters.md#verbosity"><code>‑‑verbosity</code></a> <a href="../parameters.md#min_frequency_alleles_around_cut_to_plot"><code>‑‑min_frequency_alleles_around_cut_to_plot</code></a> <a href="../parameters.md#zip_output"><code>‑‑zip_output</code></a> <a href="../parameters.md#max_rows_alleles_around_cut_to_plot"><code>‑‑max_rows_alleles_around_cut_to_plot</code></a> <a href="../parameters.md#suppress_report"><code>‑‑suppress_report</code></a> <a href="../parameters.md#place_report_in_output_folder"><code>‑‑place_report_in_output_folder</code></a> <a href="../parameters.md#debug"><code>‑‑debug</code></a> <a href="../parameters.md#crispresso_output_folder_1"><code>‑‑crispresso_output_folder_1</code></a> <a href="../parameters.md#crispresso_output_folder_2"><code>‑‑crispresso_output_folder_2</code></a> <a href="../parameters.md#sample_1_name"><code>‑‑sample_1_name</code></a> <a href="../parameters.md#sample_2_name"><code>‑‑sample_2_name</code></a> <a href="../parameters.md#reported_qvalue_cutoff"><code>‑‑reported_qvalue_cutoff</code></a> <a href="../parameters.md#disable_guardrails"><code>‑‑disable_guardrails</code></a> <a href="../parameters.md#use_matplotlib"><code>‑‑use_matplotlib</code></a> <a href="../parameters.md#halt_on_plot_fail"><code>‑‑halt_on_plot_fail</code></a>
  </p>
</div>
