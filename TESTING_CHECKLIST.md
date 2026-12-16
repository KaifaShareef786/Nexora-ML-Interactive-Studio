# Manual testing checklist

- [ ] All sidebar links open the correct page and update the breadcrumb.
- [ ] Mobile menu opens and closes.
- [ ] Theme toggle changes the presentation.
- [ ] Predictor rejects invalid inputs and updates risk output.
- [ ] Reorder calculator updates ROP, safety stock and order quantity.
- [ ] What-if sliders update the model estimate and gap.
- [ ] Model comparison populates all three model rows and confusion matrix.
- [ ] Ten 2D visualization tabs render and respond to the seeded data.
- [ ] Five 3D views rotate by pointer drag and zoom by wheel.
- [ ] Ten simulation cards recompute after slider movement.
- [ ] Eight algorithm walkthroughs support play, pause, step and reset.
- [ ] All 19 topic cards expand.
- [ ] Five artifact cards navigate to their corresponding tools.
- [ ] Dataset sources open in a new tab.
- [ ] CSV exports download and contain headers.
- [ ] 30-question quiz supports correct / incorrect feedback and restart.
- [ ] Ten Python examples switch and copy.
- [ ] Run at least one full live demonstration on a mobile device and a laptop.

Automated checks in `tests/smoke_test.js` verify basic model outputs under Node.js. They do not replace browser testing.
