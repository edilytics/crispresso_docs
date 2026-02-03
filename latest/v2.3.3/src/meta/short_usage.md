
<div data-pagefind-ignore x-data="{ open: false }" style="margin-top: 2.5em;">
  <button
    @click="open = ! open"
    :aria-expanded="open"
    aria-controls="usage-parameters"
    style="font-size: 2rem;"
    x-text="`CRISPRessoMeta Parameter List ${!open ? '(Show)' : '(Hide)'}`"
  >CRISPRessoMeta Usage (Show/Hide)</button>
  <p x-show="open" id="usage-parameters">
    CRISPRessoMeta<a href="parameters.md#crispresso_command"><code>‑‑crispresso_command</code></a>
  </p>
</div>
