from flask import Flask, request, jsonify
from app.Konto import Konto
from app.AccountsRegistry import AccountsRegistry

app = Flask(__name__)

@app.route("/api/accounts", methods=['POST'])
def create_account():
    data = request.get_json()
    print(f"Create account request: {data}")
    saldo = data.get("saldo", 0)
    konto = Konto(data["imie"], data["nazwisko"], data["pesel"], saldo)
    if AccountsRegistry.find_account_by_pesel(data["pesel"]) is None:
        AccountsRegistry.add_account(konto)
        return jsonify({"message": "Account created"}), 201
    else:
        return jsonify({"message": "Account not created, this PESEL exists in another account"}), 409

@app.route("/api/accounts/count", methods=['GET'])
def account_count():
    count = AccountsRegistry.get_accounts_count()
    return jsonify({"count": count}), 200

@app.route("/api/accounts/<pesel>", methods=['GET'])
def get_account_by_pesel(pesel):
    account = AccountsRegistry.find_account_by_pesel(pesel)
    if account:
        return jsonify({
            "imie": account.imie,
            "nazwisko": account.nazwisko,
            "pesel": account.PESEL,
            "saldo": account.saldo
        }), 200
    else:
        return jsonify({"message": "Account not found"}), 404

@app.route("/api/accounts/<pesel>", methods=['PATCH'])
def update_account(pesel):
    data = request.get_json()
    account = AccountsRegistry.find_account_by_pesel(pesel)
    if account:
        if "imie" in data:
            account.imie = data["imie"]
        if "nazwisko" in data:
            account.nazwisko = data["nazwisko"]
        if "pesel" in data:
            account.PESEL = data["pesel"]
        if "saldo" in data:
            account.saldo = data["saldo"]
        return jsonify({"message": "Account updated"}), 200
    else:
        return jsonify({"message": "Account not found"}), 404

@app.route("/api/accounts/<pesel>", methods=['DELETE'])
def delete_account(pesel):
    account = AccountsRegistry.find_account_by_pesel(pesel)
    if account:
        AccountsRegistry.accounts.remove(account)
        return jsonify({"message": "Account deleted"}), 200
    else:
        return jsonify({"message": "Account not found"}), 404
    
@app.route("/api/accounts/<pesel>/transfer", methods=['POST'])
def transfer(pesel):
    data = request.get_json()
    account = AccountsRegistry.find_account_by_pesel(pesel)
    if not account:
        return jsonify({"message": "Account not found"}), 404

    amount = data.get("amount")
    transfer_type = data.get("type")

    if transfer_type == "incoming":
        account.transfer(amount)
        return jsonify({"message": "Zlecenie przyjęto do realizacji"}), 200
    elif transfer_type == "outgoing":
        if account.saldo >= amount:
            account.transfer(-amount)
            return jsonify({"message": "Zlecenie przyjęto do realizacji"}), 200
        else:
            return jsonify({"message": "Niewystarczające środki"}), 422
    elif transfer_type == "express":
         if account.saldo >= amount:
            account.fast_transfer(amount)
            return jsonify({"message": "Zlecenie przyjęto do realizacji"}), 200
         else:
            return jsonify({"message": "Niewystarczające środki"}), 422
    else:
        return jsonify({"message": "Nieznany typ przelewu"}), 400