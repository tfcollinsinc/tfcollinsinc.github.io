/* Generate a profile for the wizard's default settings and check that it fits
 * a system with the ADRV9371 reference design's JESD204 links. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include <ad9371_pg/profile.h>
#include <ad9371_pg/target.h>

int main(void)
{
    ad9371_user_cfg_t cfg;
    ad9371_profile_t *prof = NULL;
    ad9371_target_t target;
    ad9371_target_report_t rep;
    char err[256], *text = NULL;
    size_t len = 0, i;

    ad9371_cfg_defaults(&cfg);                 /* what the wizard's GUI starts with */
    cfg.rx.output_rate_MHz = 61.44;
    cfg.rx.RFBW_MHz = 50;

    if (ad9371_generate(&cfg, &prof, err, sizeof err) != AD9371_OK) {
        fprintf(stderr, "rejected: %s\n", err);         /* the wizard's own message */
        return 1;
    }

    memset(&target, 0, sizeof target);
    snprintf(target.name, sizeof target.name, "my-board");
    target.link[AD9371_LINK_RX].M = 4;  target.link[AD9371_LINK_RX].L = 2;
    target.link[AD9371_LINK_ORX].M = 2; target.link[AD9371_LINK_ORX].L = 2;
    target.link[AD9371_LINK_TX].M = 4;  target.link[AD9371_LINK_TX].L = 4;
    target.dev_clk_source_MHz = 1228.8;     /* AD9528: 1228.8 MHz divided by 1 to 256 */
    target.dev_clk_max_div = 256;

    if (ad9371_target_check(prof, &target, &rep) != AD9371_OK) {
        for (i = 0; i < rep.n_problems; i++) fprintf(stderr, "does not fit: %s\n", rep.problem[i]);
        ad9371_profile_free(prof);
        return 3;
    }

    if (ad9371_format_profile(prof, AD9371_FORMAT_DRIVER, &text, &len, err, sizeof err) != AD9371_OK) {
        fprintf(stderr, "cannot be written: %s\n", err);
        ad9371_profile_free(prof);
        return 4;
    }
    fwrite(text, 1, len, stdout);           /* what profile_config takes */

    free(text);
    ad9371_profile_free(prof);
    return 0;
}
