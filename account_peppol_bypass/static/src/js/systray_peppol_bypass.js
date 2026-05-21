/** @odoo-module **/

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState, onWillStart } from "@odoo/owl";

class PeppolBypassSystray extends Component {
    setup() {
        this.rpc = useService("rpc");
        this.user = useService("user");
        this.notification = useService("notification");
        this.state = useState({ active: false, visible: false });

        onWillStart(async () => {
            const isAdmin = await this.user.hasGroup("base.group_system");
            if (!isAdmin) return;
            this.state.visible = true;
            const result = await this.rpc("/account_peppol_bypass/status", {});
            this.state.active = result.active;
        });
    }

    async toggle() {
        const result = await this.rpc("/account_peppol_bypass/toggle", {});
        this.state.active = result.active;
        this.notification.add(
            result.active ? "Peppol Bypass: ON" : "Peppol Bypass: OFF",
            { type: result.active ? "warning" : "info" }
        );
    }
}

PeppolBypassSystray.template = "account_peppol_bypass.SystrayItem";

registry.category("systray").add("account_peppol_bypass", {
    Component: PeppolBypassSystray,
}, { sequence: 1 });
