/** @odoo-module **/

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { rpc } from "@web/core/network/rpc";
import { user } from "@web/core/user";
import { Component, useState, onWillStart } from "@odoo/owl";

class PeppolBypassSystray extends Component {
    static template = "account_peppol_bypass.SystrayItem";

    setup() {
        this.notification = useService("notification");
        this.state = useState({ active: false, visible: false });

        onWillStart(async () => {
            const isAdmin = await user.hasGroup("base.group_system");
            if (!isAdmin) return;
            this.state.visible = true;
            const result = await rpc("/account_peppol_bypass/status", {});
            this.state.active = result.active;
        });
    }

    async toggle() {
        const result = await rpc("/account_peppol_bypass/toggle", {});
        this.state.active = result.active;
        this.notification.add(
            result.active ? "Peppol Bypass: ON" : "Peppol Bypass: OFF",
            { type: result.active ? "warning" : "info" }
        );
    }
}

registry.category("systray").add("account_peppol_bypass", {
    Component: PeppolBypassSystray,
}, { sequence: 1 });
