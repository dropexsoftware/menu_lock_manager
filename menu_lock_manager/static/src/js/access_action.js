/** @odoo-module **/
import { NavBar } from '@web/webclient/navbar/navbar';
import { patch } from "@web/core/utils/patch";
import { useService } from "@web/core/utils/hooks";
import { useState, onWillStart, useRef } from "@odoo/owl";
import { session } from "@web/session";
import { rpc } from "@web/core/network/rpc";

patch(NavBar.prototype, {
    setup() {
        super.setup();
        this.orm = useService("orm");
        this.invalid_code = false;
        this.access_state = useState({
            locked: true,
            restricted_model: false,
        });
        this.locked_records = false;
        this.secret_input = useRef('secret_input');
        this.warn_box = useRef('access_warn');
        onWillStart(async () => {
            this.locked_records = await this.orm.searchRead("res.users", [['id', '=', session.storeData["res.partner"][1].userId]], ["locked_menu_items"]);
        });
    },
    //Function for show access code
    revealCode() {
        if (this.secret_input.el.value) {
           const type = this.secret_input.el.getAttribute('type') === 'password' ? this.secret_input.el.setAttribute('type','text'): this.secret_input.el.setAttribute('type','password');
        }
    },

    onNavBarDropdownItemSelection(menu) {
        if (menu) {
            this.menu = menu;
            this.lock = false;
             //RPC Call to fetch the access control details from the res.users
             rpc(`/web/dataset/call_kw/res.users/fetch_lock_info`, {
            model: 'res.users',
            method: 'fetch_lock_info',
            args: [session.storeData["res.partner"][1].userId, menu.actionID, menu.actionModel],
            kwargs: {},
        }).then((result) => {
        this.user = result;
        //  Popup will be shown if the selected menu is in the secured menus
        //  list or action model is in the secured model list
        if(this.user.restricted_models || this.user.restricted_menu_ids.includes(menu.id)){
                    this.access_state.locked = false;
                    if (this.user.restricted_models){
                        this.access_state.restricted_model = this.user.restricted_models;
                    }
                }
                else
                {
                     this.menuService.selectMenu(this.menu);
                }
        });
        }
    },
    //Function for confirm access code and access the menu
    async validateAccess(){
        // Reset error state on every attempt
        this.invalid_code = false;
        if (this.warn_box.el) {
            this.warn_box.el.classList.add("d-none");
        }

        let matched = false;

        if (this.user.lock_mode == 'single_code'){
            this.user.multi_lock_entries.forEach((item) => {
                if (item.id == this.menu.id){
                    matched = true;
                }
            });
            if (this.user.entry_code == this.secret_input.el.value && matched){
                await this.menuService.selectMenu(this.menu);
                this.access_state.locked = true;
            }
            else{
                this.invalid_code = true;
                if (this.warn_box.el) {
                    this.warn_box.el.classList.remove("d-none");
                }
            }
        }

        if (this.user.lock_mode == 'multi_code'){
            this.user.multi_lock_entries.forEach((item) => {
                if (item.id == this.menu.id && item.code == this.secret_input.el.value){
                    matched = true;
                }
            });
            if (matched){
                await this.menuService.selectMenu(this.menu);
                this.access_state.locked = true;
            }
            else{
                this.invalid_code = true;
                if (this.warn_box.el) {
                    this.warn_box.el.classList.remove("d-none");
                }
            }
        }

        //Control access for the secured models
        if(this.user.restricted_models){
             if (this.user.entry_code == this.secret_input.el.value){
                await this.menuService.selectMenu(this.menu);
                this.access_state.locked = true;
            }
            else{
                this.invalid_code = true;
                if (this.warn_box.el) {
                    this.warn_box.el.classList.remove("d-none");
                }
            }
        }
    },
    dismissDialog() {
        this.access_state.locked = true;
    },
});