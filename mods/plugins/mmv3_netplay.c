/* Micro Machines V3 (PAL, SLES-00016) netplay host simulation catalog.
 *
 * The framework refuses netplay until the title declares which host
 * simulation profiles it has qualified (runtime/include/mod_netplay.h,
 * netplay_host_startup.hpp). This plugin registers the vanilla catalog.
 *
 * Revision 1 covers one profile only: macOS arm64, ENHANCED backend, direct
 * loopback sessions (two peers on one machine). That is the setup the local
 * determinism runs used. Online sessions and other CPUs need their own
 * qualification runs before a profile is added for them; until then the
 * runtime refuses them before the first guest cycle.
 *
 * The qualification id is SHA-256 of
 * "mmv3 netplay host profile: macos arm64 enhanced, revision 1,
 *  direct-loopback qualification run 2026-12-07" (one line, no newline).
 * Every peer must declare the same id, so changing what the profile promises
 * means a new revision and a new id. */

#include "mod_plugins.h"
#include "mod_netplay.h"
#include "netplay_host_catalog.h"

static const PSXHostProfileRule mmv3_host_rules[] = {
    {
        "mmv3.arm64.enhanced.loopback",
        1u,                                   /* revision */
        100u,                                 /* priority */
        PSX_HOST_PROFILE_DIRECT_LOOPBACK,     /* flags */
        1u,                                   /* implementation_count */
        {0x81, 0x1f, 0x9b, 0x9e, 0xe1, 0x90, 0x73, 0xe9, 0x88, 0xe0, 0x24, 0xb4, 0xcd, 0x9d, 0x20, 0xc3,
         0xff, 0x85, 0x41, 0x25, 0xef, 0xa2, 0xff, 0xe7, 0xca, 0xf2, 0xe7, 0x37, 0x67, 0xd3, 0xbd, 0x37},
        {{PSX_HOST_BACKEND_ENHANCED, 1u << PSX_HOST_ARCH_ARM64, 0u}},
    },
};

static int mmv3_host_profiles(const PSXModNetplayHostStartup *startup, PSXHostProfileCatalog *out)
{
    (void)startup;
    if (!out) return 0;
    out->rules = mmv3_host_rules;
    out->count = (uint32_t)(sizeof mmv3_host_rules / sizeof mmv3_host_rules[0]);
    return 1;
}

PSX_MOD_CONSTRUCTOR(mmv3_netplay_register)
{
    (void)psx_mod_register_vanilla_host_profiles(mmv3_host_profiles);
}
