// C06b treatment tool: expose the C06a file blackboard to forked workers.
import { claimTask, taskStates } from '../c06a/blackboard.mjs';

export const name = 'c06b-board-tool';
export const inject = ['tools'];
const OUTPUT = { type: 'object' };
const render = (_args, value) => [{ type: 'text', text: JSON.stringify(value, null, 2) }];

export async function apply(ctx) {
  const dir = process.env.C06B_BOARD_DIR;
  if (!dir) throw new Error('C06B_BOARD_DIR is required');
  ctx.tools.register({
    name: 'claim_task',
    description: 'Atomically claim one task id on the shared blackboard. Returns ok:true only for the unique winner; an already claimed task returns ok:false and the current owner.',
    parameters: {
      type: 'object',
      properties: { taskId: { type: 'string' } },
      required: ['taskId'], additionalProperties: false,
    },
    output: { schema: OUTPUT, render },
    host: 'bound',
    isConcurrencySafe: () => false,
    async execute(args, exec) {
      const agent = String(exec?.agent?.session?.id || 'unknown');
      const r = await claimTask(dir, String(args.taskId), agent);
      return JSON.parse(JSON.stringify({ ...r, agent }));
    },
  });
  ctx.tools.register({
    name: 'board_list',
    description: 'List shared tasks with open/claimed status and the current claimant.',
    parameters: { type: 'object', properties: {}, additionalProperties: false },
    output: { schema: OUTPUT, render },
    host: 'bound',
    isConcurrencySafe: () => true,
    async execute() {
      return JSON.parse(JSON.stringify({ tasks: taskStates(dir) }));
    },
  });
}
