// (function ($) {
//   'use strict';
//   if ($("#visit-sale-chart").length) {
//     const ctx = document.getElementById('visit-sale-chart');
//
//     var graphGradient1 = document.getElementById('visit-sale-chart').getContext("2d");
//     var graphGradient2 = document.getElementById('visit-sale-chart').getContext("2d");
//     var graphGradient3 = document.getElementById('visit-sale-chart').getContext("2d");
//
//     var gradientStrokeViolet = graphGradient1.createLinearGradient(0, 0, 0, 181);
//     gradientStrokeViolet.addColorStop(0, 'rgba(218, 140, 255, 1)');
//     gradientStrokeViolet.addColorStop(1, 'rgba(154, 85, 255, 1)');
//     var gradientLegendViolet = 'linear-gradient(to right, rgba(218, 140, 255, 1), rgba(154, 85, 255, 1))';
//
//     var gradientStrokeBlue = graphGradient2.createLinearGradient(0, 0, 0, 360);
//     gradientStrokeBlue.addColorStop(0, 'rgba(54, 215, 232, 1)');
//     gradientStrokeBlue.addColorStop(1, 'rgba(177, 148, 250, 1)');
//     var gradientLegendBlue = 'linear-gradient(to right, rgba(54, 215, 232, 1), rgba(177, 148, 250, 1))';
//
//     var gradientStrokeRed = graphGradient3.createLinearGradient(0, 0, 0, 300);
//     gradientStrokeRed.addColorStop(0, 'rgba(255, 191, 150, 1)');
//     gradientStrokeRed.addColorStop(1, 'rgba(254, 112, 150, 1)');
//     var gradientLegendRed = 'linear-gradient(to right, rgba(255, 191, 150, 1), rgba(254, 112, 150, 1))';
//     const bgColor1 = ["rgba(218, 140, 255, 1)"];
//     const bgColor2 = ["rgba(54, 215, 232, 1"];
//     const bgColor3 = ["rgba(255, 191, 150, 1)"];
//
//     new Chart(ctx, {
//       type: 'bar',
//       data: {
//         labels: ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG'],
//         datasets: [{
//           label: "CHN",
//           borderColor: gradientStrokeViolet,
//           backgroundColor: gradientStrokeViolet,
//           fillColor: bgColor1,
//           hoverBackgroundColor: gradientStrokeViolet,
//           pointRadius: 0,
//           fill: false,
//           borderWidth: 1,
//           fill: 'origin',
//           data: [20, 40, 15, 35, 25, 50, 30, 20],
//           barPercentage: 0.5,
//           categoryPercentage: 0.5,
//         },
//         {
//           label: "USA",
//           borderColor: gradientStrokeRed,
//           backgroundColor: gradientStrokeRed,
//           hoverBackgroundColor: gradientStrokeRed,
//           fillColor: bgColor2,
//           pointRadius: 0,
//           fill: false,
//           borderWidth: 1,
//           fill: 'origin',
//           data: [40, 30, 20, 10, 50, 15, 35, 40],
//           barPercentage: 0.5,
//           categoryPercentage: 0.5,
//         },
//         {
//           label: "UK",
//           borderColor: gradientStrokeBlue,
//           backgroundColor: gradientStrokeBlue,
//           hoverBackgroundColor: gradientStrokeBlue,
//           fillColor: bgColor3,
//           pointRadius: 0,
//           fill: false,
//           borderWidth: 1,
//           fill: 'origin',
//           data: [70, 10, 30, 40, 25, 50, 15, 30],
//           barPercentage: 0.5,
//           categoryPercentage: 0.5,
//         }
//         ]
//       },
//       options: {
//         responsive: true,
//         maintainAspectRatio: true,
//         elements: {
//           line: {
//             tension: 0.4,
//           },
//         },
//         scales: {
//           y: {
//             display: false,
//             grid: {
//               display: true,
//               drawOnChartArea: true,
//               drawTicks: false,
//             },
//           },
//           x: {
//             display: true,
//             grid: {
//               display: false,
//             },
//           }
//         },
//         plugins: {
//           legend: {
//             display: false,
//           }
//         }
//       },
//       plugins: [{
//         afterDatasetUpdate: function (chart, args, options) {
//           const chartId = chart.canvas.id;
//           var i;
//           const legendId = `${chartId}-legend`;
//           const ul = document.createElement('ul');
//           for (i = 0; i < chart.data.datasets.length; i++) {
//             ul.innerHTML += `
//               <li>
//                 <span style="background-color: ${chart.data.datasets[i].fillColor}"></span>
//                 ${chart.data.datasets[i].label}
//               </li>
//             `;
//           }
//           // alert(chart.data.datasets[0].backgroundColor);
//           return document.getElementById(legendId).appendChild(ul);
//         }
//       }]
//     });
//   }
//
//   if ($("#traffic-chart").length) {
//     const ctx = document.getElementById('traffic-chart');
//
//     var graphGradient1 = document.getElementById("traffic-chart").getContext('2d');
//     var graphGradient2 = document.getElementById("traffic-chart").getContext('2d');
//     var graphGradient3 = document.getElementById("traffic-chart").getContext('2d');
//
//     var gradientStrokeBlue = graphGradient1.createLinearGradient(0, 0, 0, 181);
//     gradientStrokeBlue.addColorStop(0, 'rgba(54, 215, 232, 1)');
//     gradientStrokeBlue.addColorStop(1, 'rgba(177, 148, 250, 1)');
//     var gradientLegendBlue = 'rgba(54, 215, 232, 1)';
//
//     var gradientStrokeRed = graphGradient2.createLinearGradient(0, 0, 0, 50);
//     gradientStrokeRed.addColorStop(0, 'rgba(255, 191, 150, 1)');
//     gradientStrokeRed.addColorStop(1, 'rgba(254, 112, 150, 1)');
//     var gradientLegendRed = 'rgba(254, 112, 150, 1)';
//
//     var gradientStrokeGreen = graphGradient3.createLinearGradient(0, 0, 0, 300);
//     gradientStrokeGreen.addColorStop(0, 'rgba(6, 185, 157, 1)');
//     gradientStrokeGreen.addColorStop(1, 'rgba(132, 217, 210, 1)');
//     var gradientLegendGreen = 'rgba(6, 185, 157, 1)';
//
//     // const bgColor1 = ["rgba(54, 215, 232, 1)"];
//     // const bgColor2 = ["rgba(255, 191, 150, 1"];
//     // const bgColor3 = ["rgba(6, 185, 157, 1)"];
//
//     new Chart(ctx, {
//       type: 'doughnut',
//       data: {
//         labels: ['Search Engines 30%', 'Direct Click 30%', 'Bookmarks Click 40%'],
//         datasets: [{
//           data: [30, 30, 40],
//           backgroundColor: [gradientStrokeBlue, gradientStrokeGreen, gradientStrokeRed],
//           hoverBackgroundColor: [
//             gradientStrokeBlue,
//             gradientStrokeGreen,
//             gradientStrokeRed
//           ],
//           borderColor: [
//             gradientStrokeBlue,
//             gradientStrokeGreen,
//             gradientStrokeRed
//           ],
//           legendColor: [
//             gradientLegendBlue,
//             gradientLegendGreen,
//             gradientLegendRed
//           ]
//         }]
//       },
//       options: {
//         cutout: 50,
//         animationEasing: "easeOutBounce",
//         animateRotate: true,
//         animateScale: false,
//         responsive: true,
//         maintainAspectRatio: true,
//         showScale: true,
//         legend: false,
//         plugins: {
//           legend: {
//             display: false,
//           }
//         }
//       },
//       plugins: [{
//         afterDatasetUpdate: function (chart, args, options) {
//           const chartId = chart.canvas.id;
//           var i;
//           const legendId = `${chartId}-legend`;
//           const ul = document.createElement('ul');
//           for (i = 0; i < chart.data.datasets[0].data.length; i++) {
//             ul.innerHTML += `
//                 <li>
//                   <span style="background-color: ${chart.data.datasets[0].legendColor[i]}"></span>
//                   ${chart.data.labels[i]}
//                 </li>
//               `;
//           }
//           return document.getElementById(legendId).appendChild(ul);
//         }
//       }]
//     });
//   }
//
//
//
//   if ($("#inline-datepicker").length) {
//     $('#inline-datepicker').datepicker({
//       enableOnReadonly: true,
//       todayHighlight: true,
//     });
//   }
//   if ($.cookie('purple-pro-banner') != "true") {
//     document.querySelector('#proBanner').classList.add('d-flex');
//     document.querySelector('.navbar').classList.remove('fixed-top');
//   } else {
//     document.querySelector('#proBanner').classList.add('d-none');
//     document.querySelector('.navbar').classList.add('fixed-top');
//   }
//
//   if ($(".navbar").hasClass("fixed-top")) {
//     document.querySelector('.page-body-wrapper').classList.remove('pt-0');
//     document.querySelector('.navbar').classList.remove('pt-5');
//   } else {
//     document.querySelector('.page-body-wrapper').classList.add('pt-0');
//     document.querySelector('.navbar').classList.add('pt-5');
//     document.querySelector('.navbar').classList.add('mt-3');
//
//   }
//   document.querySelector('#bannerClose').addEventListener('click', function () {
//     document.querySelector('#proBanner').classList.add('d-none');
//     document.querySelector('#proBanner').classList.remove('d-flex');
//     document.querySelector('.navbar').classList.remove('pt-5');
//     document.querySelector('.navbar').classList.add('fixed-top');
//     document.querySelector('.page-body-wrapper').classList.add('proBanner-padding-top');
//     document.querySelector('.navbar').classList.remove('mt-3');
//     var date = new Date();
//     date.setTime(date.getTime() + 24 * 60 * 60 * 1000);
//     $.cookie('purple-pro-banner', "true", {
//       expires: date
//     });
//   });
// })(jQuery);


(function ($) {
  'use strict';

  // ==========================================
  // CHARTS WITH REAL DATA FROM FLASK
  // ==========================================
  // Data is injected as global variables from dashboard.html:
  //   monthLabels, applicationsData, disbursementsData, paymentsData,
  //   statusLabels, statusData
  //
  // IMPORTANT: this file is now the ONLY place that builds these charts.
  // Do not also build them in an inline <script> on dashboard.html —
  // two Chart.js instances on the same <canvas> is what was causing the
  // "growing without limit" bars (both scripts drawing on top of each other).

  function destroyExistingChart(canvasEl) {
    // Chart.js keeps a registry of chart instances per canvas.
    // If one already exists (e.g. this script ran twice, or the page
    // re-rendered without a full reload), tear it down first.
    const existing = Chart.getChart(canvasEl);
    if (existing) {
      existing.destroy();
    }
  }

  // ---- Monthly Loan Activity Chart (Bar, single axis, metric-tile tabs) ----
  // Only one dataset is ever plotted at a time (Applications, Disbursed, or
  // Collected). This is deliberate: mixing a count series with dollar series
  // on one shared axis was what caused the old chart to look like it was
  // "growing without limit" whenever a big-dollar month came in.
  const activityCanvas = document.getElementById('loanActivityChart');
  if (typeof monthLabels !== 'undefined' && activityCanvas) {
    const labels = monthLabels || [];
    const series = {
      apps: applicationsData || [],
      disb: disbursementsData || [],
      pay: paymentsData || []
    };
    const labelText = { apps: 'Applications', disb: 'Disbursed ($)', pay: 'Collected ($)' };
    const colors = { apps: '#6C4DF6', disb: '#8B5CF6', pay: '#22C1A0' };

    const hasAnyData = labels.length > 0 && (
      series.apps.some(v => v > 0) || series.disb.some(v => v > 0) || series.pay.some(v => v > 0)
    );

    destroyExistingChart(activityCanvas);

    if (!hasAnyData) {
      activityCanvas.closest('.activity-chart-wrap').innerHTML =
        '<p class="text-center text-muted py-4">No loan activity data available yet.</p>';
    } else {
      let currentMetric = 'apps';
      let currentRange = 12;

      const sliceLabels = () => currentRange === 6 ? labels.slice(-6) : labels;
      const sliceData = arr => currentRange === 6 ? arr.slice(-6) : arr;
      const sum = arr => arr.reduce((a, b) => a + b, 0);
      const fmt = (metric, value) => metric === 'apps'
        ? Math.round(value).toLocaleString()
        : '$' + Math.round(value).toLocaleString();

      const chart = new Chart(activityCanvas.getContext('2d'), {
        type: 'bar',
        data: {
          labels: sliceLabels(),
          datasets: [{
            label: labelText[currentMetric],
            data: sliceData(series[currentMetric]),
            backgroundColor: colors[currentMetric],
            borderRadius: 4,
            maxBarThickness: 28
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: {
              beginAtZero: true,
              ticks: {
                precision: currentMetric === 'apps' ? 0 : undefined,
                callback: v => currentMetric === 'apps' ? v : '$' + v.toLocaleString()
              }
            }
          }
        }
      });

      function updateTotals() {
        document.getElementById('val-apps').textContent = fmt('apps', sum(sliceData(series.apps)));
        document.getElementById('val-disb').textContent = fmt('disb', sum(sliceData(series.disb)));
        document.getElementById('val-pay').textContent = fmt('pay', sum(sliceData(series.pay)));
      }

      function selectMetric(metric) {
        currentMetric = metric;
        document.querySelectorAll('.metric-tile').forEach(el => {
          el.classList.toggle('active', el.dataset.metric === metric);
        });
        chart.data.datasets[0].label = labelText[metric];
        chart.data.datasets[0].data = sliceData(series[metric]);
        chart.data.datasets[0].backgroundColor = colors[metric];
        chart.options.scales.y.ticks.precision = metric === 'apps' ? 0 : undefined;
        chart.update();
      }

      document.querySelectorAll('.metric-tile').forEach(tile => {
        tile.addEventListener('click', () => selectMetric(tile.dataset.metric));
      });

      const rangeTabs = document.getElementById('rangeTabs');
      if (rangeTabs) {
        rangeTabs.querySelectorAll('button').forEach(btn => {
          btn.addEventListener('click', () => {
            currentRange = parseInt(btn.dataset.range, 10);
            rangeTabs.querySelectorAll('button').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            chart.data.labels = sliceLabels();
            chart.data.datasets[0].data = sliceData(series[currentMetric]);
            chart.update();
            updateTotals();
          });
        });
      }

      updateTotals();
    }
  }

  // ---- Loan Status Distribution Chart (Doughnut) ----
  const statusCanvas = document.getElementById('statusChart');
  if (typeof statusLabels !== 'undefined' && statusCanvas) {
    const sLabels = statusLabels || [];
    const sData = statusData || [];
    const colorMap = {
      'PENDING': '#ffc107',
      'APPROVED': '#28a745',
      'REJECTED': '#dc3545',
      'COMPLETED': '#17a2b8'
    };
    const bgColors = sLabels.map(label => colorMap[label] || '#6c757d');

    destroyExistingChart(statusCanvas);

    new Chart(statusCanvas.getContext('2d'), {
      type: 'doughnut',
      data: {
        labels: sLabels,
        datasets: [{
          data: sData,
          backgroundColor: bgColors,
          borderWidth: 2,
          borderColor: '#fff'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: 'bottom',
            labels: { usePointStyle: true, padding: 20 }
          }
        },
        cutout: '60%'
      }
    });
  }

  // ==========================================
  // EXISTING UTILITIES (banner, datepicker, etc.)
  // ==========================================

  if ($("#inline-datepicker").length) {
    $('#inline-datepicker').datepicker({
      enableOnReadonly: true,
      todayHighlight: true,
    });
  }

  // Banner handling
  if ($.cookie('purple-pro-banner') != "true") {
    document.querySelector('#proBanner').classList.add('d-flex');
    document.querySelector('.navbar').classList.remove('fixed-top');
  } else {
    document.querySelector('#proBanner').classList.add('d-none');
    document.querySelector('.navbar').classList.add('fixed-top');
  }

  if ($(".navbar").hasClass("fixed-top")) {
    document.querySelector('.page-body-wrapper').classList.remove('pt-0');
    document.querySelector('.navbar').classList.remove('pt-5');
  } else {
    document.querySelector('.page-body-wrapper').classList.add('pt-0');
    document.querySelector('.navbar').classList.add('pt-5');
    document.querySelector('.navbar').classList.add('mt-3');
  }

  document.querySelector('#bannerClose').addEventListener('click', function () {
    document.querySelector('#proBanner').classList.add('d-none');
    document.querySelector('#proBanner').classList.remove('d-flex');
    document.querySelector('.navbar').classList.remove('pt-5');
    document.querySelector('.navbar').classList.add('fixed-top');
    document.querySelector('.page-body-wrapper').classList.add('proBanner-padding-top');
    document.querySelector('.navbar').classList.remove('mt-3');
    var date = new Date();
    date.setTime(date.getTime() + 24 * 60 * 60 * 1000);
    $.cookie('purple-pro-banner', "true", { expires: date });
  });

})(jQuery);
